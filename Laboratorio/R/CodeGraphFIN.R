###############################################################################
# Abstract:
# This script provides 19 fully annotated examples demonstrating Markov chain
# analysis and visualization in R using the markovchain, ggplot2, ggraph,
# and related packages. Each example covers a distinct application:
#
# Example 1: Tiny Weather Chain – stationarity and empirical frequencies
# Example 2: Gambler’s Ruin Path – capital trajectory simulation
# Example 3: Absorption Probabilities – hitting probabilities in gambler’s ruin
# Example 4: M/M/1 Queue – CTMC simulation and jump‐chain structure
# Example 5: 2nd‐Order DNA Chain – 2‐mer transition heatmap
# Example 6: Markov Reward Process – cumulative rewards on weather chain
# Example 7: Convergence to Stationarity – distribution evolution over steps
# Example 8: Random Ergodic 5×5 Chain – random stochastic matrix visualization
# Example 9: MLE from Synthetic Data – fit weather chain by MLE
# Example 10: Credit Rating Transition Chain – long‐run rating distribution
# Example 11: Business Cycle Regime‐Switching – regime simulation path
# Example 12: Customer Loyalty Cohort Dynamics – cohort proportion over months
# Example 13: Exchange Rate Regime Switching & MLE Fit – true vs. estimated
# Example 14: Markov Reward: GDP Growth in Business Cycles – reward simulation
# Example 15: Expected Steps to Default – fundamental matrix analysis
# Example 16: MLE Fit on Historical Weather Data – compare true vs. estimated
# Example 17: Customer Lifecycle MLE – fit active/dormant/churned chain
# Example 18: Supply‐Chain Node Status MLE – fit 5‐state process
# Example 19: SEIRD Epidemic Model – absorption probabilities comparison
#
# Inputs:
# - Built‐in and simulated datasets for each example
#
# Outputs:
# - Markov chain objects, transition matrices, distributions
# - Network structure plots via ggraph
# - Line, bar, and heat‐map visualizations via ggplot2
###############################################################################

# 1) List all required CRAN packages
needed <- c(
  "markovchain",  # core Markov chain functionality
  "ggplot2",      # plotting
  "dplyr",        # data manipulation
  "tidyr",        # data reshaping
  "reshape2",     # melt helper
  "viridis",      # color scales
  "gridExtra",    # arrange multiple ggplots
  "igraph",       # underlying graph object
  "ggraph",       # graph plotting with ggplot grammar
  "tidygraph",    # tidy interface to igraph
  "expm"          # matrix exponentiation (CTMC)
)

# 2) Install any missing packages from CRAN
to_install <- setdiff(needed, installed.packages()[, "Package"])
if (length(to_install)) install.packages(to_install)

# 3) Load all libraries
library(markovchain)  # Markov chain objects & methods
library(ggplot2)      # Grammar of graphics
library(dplyr)        # Data manipulation (pipes, etc.)
library(tidyr)        # pivot_longer, etc.
library(reshape2)     # melt()
library(viridis)      # color scales for ggplot2
library(gridExtra)    # grid.arrange() for multiple plots
library(igraph)       # graph data structures
library(tidygraph)    # as_tbl_graph()
library(ggraph)       # plotting graphs with ggplot2
library(expm)         # matrix power for CTMC

# 4) Verify markovchain version ≥ 0.6.0
if (packageVersion("markovchain") < "0.6.0") {
  stop("Please update markovchain to version 0.6.0 or higher.")
}

# 5) Set a random seed for reproducibility of simulations
set.seed(42)

# 6) Define a safe log2 function that returns 0 for input 0
log2_safe <- function(x) {
  ifelse(x == 0, 0, log2(x))
}


###############################################################################
# EXAMPLE 01 — Tiny Weather Chain
#
# 1) Define three weather states: Sunny, Cloudy, Rainy.
# 2) Build a 3×3 transition matrix P1 with given probabilities.
# 3) Create a `markovchain` object from P1.
# 4) Visualize the chain structure with ggraph (force‐directed).
# 5) Compute the theoretical stationary distribution π.
# 6) Simulate 100 steps from "Sunny" and plot empirical frequencies.
###############################################################################

# Define state names
weather_states <- c("Sunny", "Cloudy", "Rainy")

# Construct the transition matrix P1 by row
P1 <- matrix(
  c(0.7, 0.2, 0.1,  # from Sunny → Sunny/Cloudy/Rainy
    0.3, 0.4, 0.3,  # from Cloudy → ...
    0.2, 0.5, 0.3   # from Rainy → ...
  ),
  nrow = 3, byrow = TRUE,
  dimnames = list(weather_states, weather_states)
)

# Instantiate the Markov chain object
weather_mc <- new(
  "markovchain",
  name = "Weather",
  states = weather_states,
  byrow = TRUE,
  transitionMatrix = P1
)

# Convert transition matrix to a tidygraph object for plotting
weather_graph <- as_tbl_graph(
  graph_from_adjacency_matrix(P1, mode = "directed", weighted = TRUE)
)

# Plot the chain graph with repelled labels to avoid overlap
ggraph(weather_graph, layout = "fr") +
  geom_edge_link(aes(width = weight), alpha = 0.8, arrow = arrow(length = unit(4, 'pt'))) +
  geom_node_point(size = 5) +
  geom_node_text(aes(label = name), repel = TRUE) +
  ggtitle("Ex01 – Weather Chain Structure") +
  theme_void()

# Compute the theoretical stationary (steady‐state) distribution
pi_weather <- steadyStates(weather_mc)[1, ]

# Simulate 100 transitions starting from "Sunny"
sim1 <- data.frame(
  state = rmarkovchain(n = 100, object = weather_mc, t0 = "Sunny")
)

# Bar plot of empirical frequencies vs. theoretical π
ggplot(sim1, aes(x = state)) +
  geom_bar(fill = "steelblue") +
  labs(
    title    = "Ex01 – Empirical Frequencies After 100 Steps",
    subtitle = paste("Stationary π =", paste(round(pi_weather, 3), collapse = ", ")),
    x        = "State",
    y        = "Count"
  ) +
  theme_minimal()


###############################################################################
# EXAMPLE 02 — Gambler’s Ruin Path
#
# 1) Set capital states from "0" to "10".
# 2) Build P2 so you win/lose one unit with p=0.5; 0 and 10 absorb.
# 3) Create `markovchain` object for gambler’s ruin.
# 4) Visualize the chain graph via ggraph.
# 5) Simulate 50 steps from capital "5" and plot the trajectory.
###############################################################################

# Define the number of non‐absorbing states
N <- 10
states2 <- as.character(0:N)

# Initialize an (N+1)x(N+1) zero matrix
P2 <- matrix(0, nrow = N + 1, ncol = N + 1, dimnames = list(states2, states2))

# Fill interior states 1–9 with win/lose probabilities
for (i in 1:(N - 1)) {
  P2[i + 1, i]   <- 0.5  # move to i-1 (lose $1)
  P2[i + 1, i + 2] <- 0.5  # move to i+1 (win $1)
}

# Set absorbing states at 0 and N
P2["0", "0"]     <- 1
P2[as.character(N), as.character(N)] <- 1

# Normalize rows to sum to 1 (just in case)
P2 <- sweep(P2, 1, rowSums(P2), "/")

# Build the Markov chain
gamb_mc <- new(
  "markovchain",
  name = "Gambler",
  states = states2,
  byrow = TRUE,
  transitionMatrix = P2
)

# Convert to tidygraph for plotting
gamb_graph <- as_tbl_graph(
  graph_from_adjacency_matrix(P2, mode = "directed", weighted = TRUE)
)

# Plot gambler's ruin chain structure
ggraph(gamb_graph, layout = "fr") +
  geom_edge_link(aes(width = weight), alpha = 0.8, arrow = arrow(length = unit(4, 'pt'))) +
  geom_node_point(size = 4) +
  geom_node_text(aes(label = name), repel = TRUE) +
  ggtitle("Ex02 – Gambler’s Ruin Chain Structure") +
  theme_void()

# Simulate a path of 50 steps starting at capital "5"
traj2 <- rmarkovchain(n = 50, object = gamb_mc, t0 = "5")
df2 <- data.frame(
  step    = seq_along(traj2),
  capital = as.numeric(traj2)
)

# Line plot of capital trajectory
ggplot(df2, aes(x = step, y = capital)) +
  geom_line(color = "darkgreen") +
  labs(
    title = "Ex02 – Gambler’s Ruin Path (50 Steps)",
    x     = "Step",
    y     = "Capital"
  ) +
  theme_minimal()


###############################################################################
# EXAMPLE 03 — Absorption Probabilities
#
# 1) Use the gambler's ruin chain from Ex02.
# 2) Compute probability of hitting 10 before 0 for each start.
# 3) Visualize via chain graph & absorption‐probability curve.
###############################################################################

# Compute full absorption probabilities matrix
ap <- absorptionProbabilities(gamb_mc)

# Initialize win‐prob vector for states 0–10
winProb <- setNames(numeric(N + 1), states2)
winProb["0"]  <- 0   # at 0, already lost
winProb[as.character(N)] <- 1  # at N, already won

# Fill in for transient states 1–(N-1)
for (s in states2[2:N]) {
  winProb[s] <- ap[s, as.character(N)]
}

# Plot the same chain structure again (or reuse gamb_graph)
ggraph(gamb_graph, layout = "fr") +
  geom_edge_link(aes(width = weight), alpha = 0.6, arrow = arrow(length = unit(4, 'pt'))) +
  geom_node_point(size = 4) +
  geom_node_text(aes(label = name), repel = TRUE) +
  ggtitle("Ex03 – Gambler’s Ruin Chain (Reused)") +
  theme_void()

# Data frame of start vs win probability
df3 <- data.frame(
  start   = 0:N,
  winProb = winProb
)

# Plot P(win) vs starting capital
ggplot(df3, aes(x = start, y = winProb)) +
  geom_line(size = 1) +
  geom_point(size = 2) +
  labs(
    title = "Ex03 – P(reach $10 before $0)",
    x     = "Initial Capital",
    y     = "P(win)"
  ) +
  theme_minimal()


###############################################################################
# EXAMPLE 04 — M/M/1 QUEUE (manual CTMC sim)
#
# 1) Define a function to simulate a truncated M/M/1 queue up to time T.
# 2) Use λ=0.8, μ=1.0, capacity K=5, Tmax=20.
# 3) Build a CTMC object via expm for plotting chain structure.
# 4) Visualize the embedded jump‐chain graph.
# 5) Simulate and plot the queue length over time.
###############################################################################

simulate_mm1 <- function(lambda, mu, K, T) {
  # Initialize state, time, and record vectors
  state  <- 0
  time   <- 0
  times  <- c(time)
  states <- c(state)
  
  # Loop until simulation time exceeds T
  while (TRUE) {
    # Determine total exit rate from current state
    rate_out <- if (state == 0) {
      lambda
    } else if (state == K) {
      mu
    } else {
      lambda + mu
    }
    # Draw holding time from Exp(rate_out)
    hold <- rexp(1, rate_out)
    if (time + hold > T) break
    time <- time + hold
    
    # Decide jump up/down or boundary reflection
    state <- if (state == 0) {
      1
    } else if (state == K) {
      K - 1
    } else {
      sample(c(state + 1, state - 1), 1, prob = c(lambda, mu))
    }
    
    # Record new time and state
    times  <- c(times, time)
    states <- c(states, state)
  }
  
  # Return data frame of event times and states
  data.frame(time = times, state = states)
}

# CTMC generator matrix Q (for demonstration; not used in plot)
lambda <- 0.8; mu <- 1.0; K <- 5; Tmax <- 20
# Build adjacency matrix of possible jumps for plotting
Q_matrix <- matrix(0, nrow = K + 1, ncol = K + 1)
for (i in 0:K) {
  if (i > 0)     Q_matrix[i + 1, i]   <- mu
  if (i < K)     Q_matrix[i + 1, i + 2] <- lambda
}
diag(Q_matrix) <- -rowSums(Q_matrix)

# Convert CTMC jump‐chain to a tidygraph
mm1_graph <- as_tbl_graph(
  graph_from_adjacency_matrix((Q_matrix != 0) * 1, mode = "directed") )
E(mm1_graph)$weight <- as.vector((Q_matrix != 0)[Q_matrix != 0])

# Plot the embedded jump‐chain structure
ggraph(mm1_graph, layout = "fr") +
  geom_edge_link(aes(width = weight), alpha = 0.6, arrow = arrow(length = unit(4, 'pt'))) +
  geom_node_point(size = 4) +
  geom_node_text(aes(label = name), repel = TRUE) +
  ggtitle("Ex04 – M/M/1 Embedded Jump Chain") +
  theme_void()

# Run the manual CTMC simulation and plot queue length over time
df4 <- simulate_mm1(lambda, mu, K, Tmax)
ggplot(df4, aes(x = time, y = state)) +
  geom_step(size = 1) +
  labs(
    title = "Ex04 – M/M/1 Queue CTMC Path (Manual Sim)",
    x     = "Time",
    y     = "Number in System"
  ) +
  theme_minimal()


###############################################################################
# EXAMPLE 05 — 2nd-ORDER DNA CHAIN HEAT‐MAP
#
# 1) Assume dna_seq, states_2mer, counts are defined externally.
# 2) Build the 2nd‐order transition matrix P_ho2.
# 3) Visualize the chain graph of 2‐mers via ggraph.
# 4) Melt P_ho2 to long format and plot heat map.
###############################################################################

# Suppose P_ho2 is already defined as a named matrix of 16×16 2-mer → 2-mer
# For illustration, convert to tidygraph if available:
if (exists("P_ho2")) {
  dna_graph <- as_tbl_graph(
    graph_from_adjacency_matrix(P_ho2, mode = "directed", weighted = TRUE)
  )
  # Plot the 2nd‐order chain structure
  ggraph(dna_graph, layout = "fr") +
    geom_edge_link(aes(width = weight), alpha = 0.4) +
    geom_node_point(size = 3) +
    geom_node_text(aes(label = name), repel = TRUE) +
    ggtitle("Ex05 – 2nd‐Order DNA Chain Structure") +
    theme_void()
}

# Melt the transition matrix into From/To/Prob columns
df5 <- reshape2::melt(
  P_ho2,
  varnames   = c("From", "To"),
  value.name = "Prob"
)

# Plot heat map of empirical transition probabilities
ggplot(df5, aes(x = From, y = To, fill = Prob)) +
  geom_tile() +
  scale_fill_viridis() +
  theme(
    axis.text.x = element_text(angle = 90, vjust = 0.5, hjust = 1)
  ) +
  labs(
    title = "Ex05 – Empirical 2nd‐Order DNA Transition Probabilities",
    x     = "Current 2‐mer",
    y     = "Next 2‐mer"
  )


###############################################################################
# EXAMPLE 06 — Markov Reward Process
#
# 1) Define numeric rewards for each weather state.
# 2) Simulate a 200‐step Markov chain path from "Sunny".
# 3) Compute cumulative reward at each step.
# 4) Visualize the chain structure with ggraph.
# 5) Plot cumulative reward vs. step with ggplot2.
###############################################################################

# Define reward for each weather state
reward_vec <- c(Sunny = 1, Cloudy = 0.5, Rainy = 0)    # map each state to a numeric reward

# Simulate 200‐step weather path starting from "Sunny"
path6 <- rmarkovchain(
  n      = 200,         # number of steps to simulate
  object = weather_mc,  # weather chain defined in Ex01
  t0     = "Sunny"      # initial state
)

# Build a data frame of step index and cumulative reward
df6 <- data.frame(
  step      = 1:200,                # step numbers 1 to 200
  cumReward = cumsum(reward_vec[path6]) # cumulative sum of rewards along the path
)

# Convert the weather transition matrix P1 to a tidygraph object
weather_graph <- as_tbl_graph(
  graph_from_adjacency_matrix(P1, mode = "directed", weighted = TRUE)
)

# Plot the weather chain structure with repelled labels
ggraph(weather_graph, layout = "fr") +
  geom_edge_link(aes(width = weight),          # edge width proportional to transition probability
                 arrow = arrow(length = unit(4, 'pt')), 
                 alpha = 0.8) +                # semi‐transparent edges
  geom_node_point(size = 5) +                  # draw nodes
  geom_node_text(aes(label = name),            # label nodes with state names
                 repel = TRUE) +               # repel labels to avoid overlap
  ggtitle("Ex06 – Weather Chain Structure") + 
  theme_void()                                  # minimal, no axes

# Plot cumulative reward over steps
ggplot(df6, aes(x = step, y = cumReward)) +
  geom_line() +                                # line plot
  labs(
    title = "Ex06 – Cumulative Reward (Weather)",
    x     = "Step",
    y     = "Cumulative Reward"
  ) +
  theme_minimal()                              # clean theme


###############################################################################
# EXAMPLE 07 — Convergence to Stationarity
#
# 1) Define initial distribution over weather states.
# 2) Compute distribution at steps 0–20 via matrix powers.
# 3) Assemble data frame of probabilities.
# 4) Visualize chain with ggraph.
# 5) Plot convergence curves for each state.
###############################################################################

# Initial probability vector: 100% Sunny at step 0
init <- c(1, 0, 0)  # corresponds to c(Sunny, Cloudy, Rainy)

# Compute distributions for steps 0 through 20: init %*% (P1^n)
dists <- sapply(
  0:20,                     # steps 0 to 20
  function(n) init %*% (P1 %^% n)  # matrix exponentiation and multiplication
)

# Prepare data frame for ggplot2
df7 <- data.frame(
  step  = rep(0:20, each = length(weather_states)), # step index repeated per state
  state = rep(weather_states, times = 21),          # state names repeated for each step
  prob  = as.vector(dists)                          # flatten probability matrix
)

# Convert P1 into tidygraph for structure plot
weather_graph <- as_tbl_graph(
  graph_from_adjacency_matrix(P1, mode = "directed", weighted = TRUE)
)

# Plot the weather chain structure
ggraph(weather_graph, layout = "fr") +
  geom_edge_link(aes(width = weight), arrow = arrow(length = unit(4, 'pt')), alpha = 0.8) +
  geom_node_point(size = 5) +
  geom_node_text(aes(label = name), repel = TRUE) +
  ggtitle("Ex07 – Weather Chain Structure") +
  theme_void()

# Plot convergence to stationary distribution
ggplot(df7, aes(x = step, y = prob, color = state)) +
  geom_line(size = 1) +                        # lines for each state
  labs(
    title = "Ex07 – Convergence to Stationary Distribution",
    x     = "Step",
    y     = "Probability"
  ) +
  theme_minimal()


###############################################################################
# EXAMPLE 08 — Random Ergodic 5×5 Chain
#
# 1) Generate a random 5×5 stochastic matrix.
# 2) Build a markovchain object from it.
# 3) Visualize chain with ggraph.
# 4) Melt to long format.
# 5) Plot heatmap of P8.
###############################################################################

# Generate and normalize a random 5×5 matrix
P8 <- matrix(runif(25), nrow = 5)  # uniform random entries
P8 <- P8 / rowSums(P8)             # normalize each row to sum to 1

# Assign state names "a"–"e"
rownames(P8) <- letters[1:5]  # row names
colnames(P8) <- letters[1:5]  # column names

# Instantiate the markovchain object
mc8 <- new(
  "markovchain",
  name             = "Random5",
  states           = letters[1:5],
  byrow            = TRUE,
  transitionMatrix = P8
)

# Convert P8 into tidygraph for plotting
random_graph <- as_tbl_graph(
  graph_from_adjacency_matrix(P8, mode = "directed", weighted = TRUE)
)

# Plot the random ergodic chain structure
ggraph(random_graph, layout = "fr") +
  geom_edge_link(aes(width = weight), arrow = arrow(length = unit(4, 'pt')), alpha = 0.8) +
  geom_node_point(size = 5) +
  geom_node_text(aes(label = name), repel = TRUE) +
  ggtitle("Ex08 – Random Ergodic 5×5 Chain Structure") +
  theme_void()

# Melt P8 into long format for heatmap
df8 <- as.data.frame(P8) %>%              # convert to data frame
  rownames_to_column(var = "From") %>%    # make "From" column
  pivot_longer(
    cols      = -From,                    # all other columns
    names_to  = "To",                     # new "To" column
    values_to = "Prob"                    # probability values
  )

# Plot heatmap of transition probabilities
ggplot(df8, aes(x = From, y = To, fill = Prob)) +
  geom_tile() +
  scale_fill_viridis() +
  theme(
    axis.text.x = element_text(angle = 90, vjust = 0.5, hjust = 1)
  ) +
  labs(
    title = "Ex08 – Transition Probability Heatmap",
    x     = "From State",
    y     = "To State"
  )


###############################################################################
# EXAMPLE 09 — MLE from Synthetic Data
#
# 1) Simulate 300 iid weather observations.
# 2) Fit a Markov chain via MLE.
# 3) Extract estimated P9.
# 4) Plot chain via ggraph.
# 5) Melt P9 and plot heatmap.
###############################################################################

# Simulate synthetic weather data
obs9 <- sample(
  weather_states,           # possible states
  size    = 300,            # number of samples
  replace = TRUE,           # with replacement
  prob    = c(0.5, 0.3, 0.2) # sampling probabilities
)

# Fit a Markov chain to the data by maximum likelihood
fit9 <- markovchainFit(data = obs9)             # fit object
P9   <- fit9$estimate@transitionMatrix          # extract transition matrix

# Convert estimated matrix P9 into tidygraph
estim_graph <- as_tbl_graph(
  graph_from_adjacency_matrix(P9, mode = "directed", weighted = TRUE)
)

# Plot the estimated chain structure
ggraph(estim_graph, layout = "fr") +
  geom_edge_link(aes(width = weight), arrow = arrow(length = unit(4, 'pt')), alpha = 0.8) +
  geom_node_point(size = 5) +
  geom_node_text(aes(label = name), repel = TRUE) +
  ggtitle("Ex09 – Estimated Weather Chain Structure") +
  theme_void()

# Melt P9 for heatmap plotting
df9 <- as.data.frame(P9) %>%              # to data frame
  rownames_to_column(var = "From") %>%    # add "From" column
  pivot_longer(
    cols      = -From,                    # all other columns
    names_to  = "To",                     # "To" column
    values_to = "Prob"                    # probability values
  )

# Plot heatmap of estimated transition probabilities
ggplot(df9, aes(x = From, y = To, fill = Prob)) +
  geom_tile() +
  scale_fill_viridis_c() +
  labs(
    title = "Ex09 – MLE Transition Matrix Heatmap",
    x     = "From",
    y     = "To"
  ) +
  theme_minimal()


###############################################################################
# EXAMPLE 10 — Credit Rating Transition Chain
#
# 1) Define credit rating states AAA→D and P10.
# 2) Build markovchain object credit_mc.
# 3) Compute stationary π.
# 4) Plot chain via ggraph.
# 5) Bar plot long‐run probabilities.
###############################################################################

# Define rating states vector
rating_states <- c("AAA","AA","A","BBB","BB","B","CCC","D")  # credit ratings

# Define one‐year transition matrix P10 by rows
P10 <- matrix(
  c(0.90,0.08,0.01,0.00,0.00,0.00,0.00,0.01,
    0.02,0.88,0.07,0.02,0.00,0.00,0.00,0.01,
    0.00,0.03,0.85,0.08,0.03,0.00,0.00,0.01,
    0.00,0.00,0.05,0.80,0.10,0.03,0.01,0.01,
    0.00,0.00,0.00,0.10,0.75,0.10,0.04,0.01,
    0.00,0.00,0.00,0.00,0.10,0.70,0.10,0.10,
    0.00,0.00,0.00,0.00,0.00,0.15,0.60,0.25,
    0.00,0.00,0.00,0.00,0.00,0.00,0.00,1.00
  ),
  byrow = TRUE, nrow = 8,
  dimnames = list(rating_states, rating_states)
)

# Create the markovchain object
credit_mc <- new(
  "markovchain",
  name             = "CreditRating",
  states           = rating_states,
  byrow            = TRUE,
  transitionMatrix = P10
)

# Compute stationary distribution
pi_credit <- steadyStates(credit_mc)[1, ]  # extract first (and only) row

# Convert credit rating chain to tidygraph
credit_graph <- as_tbl_graph(
  graph_from_adjacency_matrix(P10, mode = "directed", weighted = TRUE)
)

# Plot credit rating chain structure
ggraph(credit_graph, layout = "fr") +
  geom_edge_link(aes(width = weight), arrow = arrow(length = unit(4, 'pt')), alpha = 0.8) +
  geom_node_point(size = 5) +
  geom_node_text(aes(label = name), repel = TRUE) +
  ggtitle("Ex10 – Credit Rating Chain Structure") +
  theme_void()

# Prepare data frame for stationary bar plot
df10 <- data.frame(
  State = rating_states,  # rating levels
  Prob  = pi_credit       # corresponding stationary probabilities
)

# Bar plot of long‐run credit rating distribution
ggplot(df10, aes(x = State, y = Prob, fill = State)) +
  geom_col(show.legend = FALSE) +
  labs(
    title = "Ex10 – Long‐Run Credit Rating Distribution",
    x     = "Rating",
    y     = "Stationary Probability"
  ) +
  theme_minimal()


###############################################################################
# EXAMPLE 11 — Business Cycle Regime‐Switching
#
# 1) Define regimes Expansion→Trough and P11.
# 2) Build markovchain object cycle_mc.
# 3) Simulate 200 transitions from "Expansion".
# 4) Plot chain via ggraph.
# 5) Step plot of regime path vs. step.
###############################################################################

# Define business cycle regime states
cycle_states <- c("Expansion","Peak","Recession","Trough")  # regimes

# Define transition matrix P11 by rows
P11 <- matrix(
  c(0.85,0.10,0.05,0.00,
    0.00,0.00,1.00,0.00,
    0.30,0.00,0.00,0.70,
    1.00,0.00,0.00,0.00),
  byrow = TRUE, nrow = 4,
  dimnames = list(cycle_states, cycle_states)
)

# Create the markovchain object
cycle_mc <- new(
  "markovchain",
  name             = "BusinessCycle",
  states           = cycle_states,
  byrow            = TRUE,
  transitionMatrix = P11
)

# Simulate 200 regime transitions starting from "Expansion"
set.seed(2025)  # reproducibility
path11 <- rmarkovchain(
  n      = 200,       # number of transitions
  object = cycle_mc,  # chain object
  t0     = "Expansion" # initial regime
)

# Convert business cycle chain to tidygraph
cycle_graph <- as_tbl_graph(
  graph_from_adjacency_matrix(P11, mode = "directed", weighted = TRUE)
)

# Plot business cycle chain structure
ggraph(cycle_graph, layout = "fr") +
  geom_edge_link(aes(width = weight), arrow = arrow(length = unit(4, 'pt')), alpha = 0.8) +
  geom_node_point(size = 5) +
  geom_node_text(aes(label = name), repel = TRUE) +
  ggtitle("Ex11 – Business Cycle Chain Structure") +
  theme_void()

# Build data frame of step indices and regimes
df11 <- data.frame(
  step  = 0:200,               # include initial at 0
  state = c("Expansion", path11) # regime at each step
)

# Step plot of regime over time
ggplot(df11, aes(x = step, y = state)) +
  geom_step() +
  labs(
    title = "Ex11 – Business Cycle Path (200 Steps)",
    x     = "Step",
    y     = "Regime"
  ) +
  theme_minimal()


###############################################################################
# EXAMPLE 12 — Customer Loyalty Cohort Dynamics
#
# 1) Define loyalty states New→Lapsed and P12.
# 2) Build markovchain object loyalty_mc.
# 3) Compute cohort distribution over months 0–12.
# 4) Plot chain via ggraph.
# 5) Line plot of cohort proportions over time.
###############################################################################

# Define customer loyalty states
loyalty_states <- c("New","Occasional","Regular","Lapsed")  # segments

# Define transition matrix P12 by rows
P12 <- matrix(
  c(0.50,0.30,0.10,0.10,
    0.10,0.40,0.40,0.10,
    0.10,0.10,0.70,0.10,
    0.20,0.00,0.00,0.80),
  byrow = TRUE, nrow = 4,
  dimnames = list(loyalty_states, loyalty_states)
)

# Create the markovchain object
loyalty_mc <- new(
  "markovchain",
  name             = "CustomerLoyalty",
  states           = loyalty_states,
  byrow            = TRUE,
  transitionMatrix = P12
)

# Initial cohort: all New at month 0
init12 <- c(1, 0, 0, 0)  

# Compute distribution for months 0–12
dists12 <- sapply(
  0:12,                   # months
  function(n) init12 %*% (P12 %^% n)  # distribution at month n
)

# Build data frame for plotting
df12 <- data.frame(
  Month = rep(0:12, each = 4),     # month index repeated per state
  State = rep(loyalty_states, 13), # state names repeated
  Prob  = as.vector(dists12)       # flatten distribution matrix
)

# Convert loyalty chain to tidygraph
loyal_graph <- as_tbl_graph(
  graph_from_adjacency_matrix(P12, mode = "directed", weighted = TRUE)
)

# Plot the loyalty chain structure
ggraph(loyal_graph, layout = "fr") +
  geom_edge_link(aes(width = weight), arrow = arrow(length = unit(4, 'pt')), alpha = 0.8) +
  geom_node_point(size = 5) +
  geom_node_text(aes(label = name), repel = TRUE) +
  ggtitle("Ex12 – Customer Loyalty Chain Structure") +
  theme_void()

# Line plot of cohort distribution over time
ggplot(df12, aes(x = Month, y = Prob, color = State)) +
  geom_line(size = 1) +
  labs(
    title = "Ex12 – Customer Cohort Distribution Over 12 Months",
    x     = "Month",
    y     = "Proportion"
  ) +
  theme_minimal()


###############################################################################
# EXAMPLE 13 — Exchange Rate Regime Switching & MLE Fit
#
# 1) Define FX regimes and P13.
# 2) Simulate 300-day regime path and fit MLE.
# 3) Extract P13_hat.
# 4) Plot true & estimated chain via ggraph.
# 5) Bar plot comparison of True vs MLE probabilities.
###############################################################################

# Define FX regime states
fx_states <- c("Pegged","ManagedFloat","FreeFloat")  # regimes

# Define transition matrix P13 by rows
P13 <- matrix(
  c(0.80,0.15,0.05,
    0.10,0.75,0.15,
    0.05,0.10,0.85),
  byrow = TRUE, nrow = 3,
  dimnames = list(fx_states, fx_states)
)

# Create the markovchain object
fx_mc <- new(
  "markovchain",
  name             = "FXRegime",
  states           = fx_states,
  byrow            = TRUE,
  transitionMatrix = P13
)

# Simulate 300 days starting at "Pegged"
set.seed(31415)  # reproducibility
obs13 <- rmarkovchain(
  n      = 300,       # number of days
  object = fx_mc,     # true FX regime chain
  t0     = "Pegged"   # initial regime
)

# Fit MLE chain to simulated data
fit13   <- markovchainFit(data = obs13)  # fit object
P13_hat <- fit13$estimate@transitionMatrix  # estimated matrix

# Convert true chain to tidygraph
fx_graph_true <- as_tbl_graph(
  graph_from_adjacency_matrix(P13, mode = "directed", weighted = TRUE)
)

# Plot true FX regime chain structure
ggraph(fx_graph_true, layout = "fr") +
  geom_edge_link(aes(width = weight), arrow = arrow(length = unit(4, 'pt')), alpha = 0.8) +
  geom_node_point(size = 5) +
  geom_node_text(aes(label = name), repel = TRUE) +
  ggtitle("Ex13 – True FX Regime Chain Structure") +
  theme_void()

# Convert estimated matrix to tidygraph
fx_graph_est <- as_tbl_graph(
  graph_from_adjacency_matrix(P13_hat, mode = "directed", weighted = TRUE)
)

# Plot estimated FX regime chain structure
ggraph(fx_graph_est, layout = "fr") +
  geom_edge_link(aes(width = weight), arrow = arrow(length = unit(4, 'pt')), alpha = 0.8) +
  geom_node_point(size = 5) +
  geom_node_text(aes(label = name), repel = TRUE) +
  ggtitle("Ex13 – Estimated FX Regime Chain Structure") +
  theme_void()

# Prepare data for True vs MLE comparison
df13 <- data.frame(
  From = rep(fx_states, each = 3),    # origin states
  To   = rep(fx_states, times = 3),   # destination states
  True = as.vector(P13),              # true probabilities
  MLE  = as.vector(P13_hat)           # estimated probabilities
) %>%
  pivot_longer(cols = c(True, MLE), names_to = "Type", values_to = "Prob") # long format

# Bar plot of True vs MLE probabilities per To state
ggplot(df13, aes(x = From, y = Prob, fill = Type)) +
  geom_col(position = "dodge") +
  facet_wrap(~ To) +
  labs(
    title = "Ex13 – True vs MLE FX Regime Probabilities",
    x     = "From State",
    y     = "Probability"
  ) +
  theme_minimal()


###############################################################################
# EXAMPLE 14 — Markov Reward: GDP Growth in Business Cycles
#
# 1) Define growth rewards per regime.
# 2) Simulate 500‐step regime path.
# 3) Compute GDP index by cumprod(1 + reward).
# 4) Plot chain via ggraph.
# 5) Plot GDP index vs step.
###############################################################################

# Define GDP growth reward for each regime
growth_reward <- c(
  Expansion = 0.03,  # 3% growth
  Peak      = 0.01,  # 1% growth
  Recession = -0.02, # -2% contraction
  Trough    = 0.00   # 0% growth
)

# Simulate a 500‐step regime path starting at "Expansion"
set.seed(2718)  # reproducibility
path14 <- rmarkovchain(
  n      = 500,        # number of steps
  object = cycle_mc,   # business cycle chain from Ex11
  t0     = "Expansion" # initial regime
)

# Compute GDP index as cumulative product of (1 + growth rate)
gdp_index <- cumprod(1 + growth_reward[path14])  # vector of 500 index values

# Assemble data frame for plotting GDP index
df14 <- data.frame(
  Step = 1:500,  # time steps
  GDP  = gdp_index # index values
)

# Convert business cycle chain to tidygraph
cycle_graph <- as_tbl_graph(
  graph_from_adjacency_matrix(P11, mode = "directed", weighted = TRUE)
)

# Plot business cycle chain structure
ggraph(cycle_graph, layout = "fr") +
  geom_edge_link(aes(width = weight), arrow = arrow(length = unit(4, 'pt')), alpha = 0.8) +
  geom_node_point(size = 5) +
  geom_node_text(aes(label = name), repel = TRUE) +
  ggtitle("Ex14 – Business Cycle Chain Structure") +
  theme_void()

# Line plot of simulated GDP index over time
ggplot(df14, aes(x = Step, y = GDP)) +
  geom_line() +
  labs(
    title = "Ex14 – Simulated GDP Index via Markov Reward Process",
    x     = "Time Step",
    y     = "GDP Index (base=1)"
  ) +
  theme_minimal()


###############################################################################
# EXAMPLE 15 — Expected Steps to Default from Credit Ratings
#
# 1) Identify transient vs absorbing states in credit chain.
# 2) Compute fundamental matrix N = (I–Q)^(-1).
# 3) Sum rows of N to get expected steps to absorption.
# 4) Plot chain via ggraph.
# 5) Bar plot of expected steps to default.
###############################################################################

# Reuse rating_states and P10 from Ex10
rating_states <- c("AAA","AA","A","BBB","BB","B","CCC","D")  # credit ratings
P10           <- credit_mc@transitionMatrix                 # extract P10

# Identify absorbing ("D") and transient states
abs_states   <- "D"                              # absorbing default state
trans_states <- setdiff(rating_states, abs_states)  # all other ratings

# Extract Q: transient->transient submatrix
Q <- P10[trans_states, trans_states]  # square matrix for transient states

# Compute the fundamental matrix N = (I - Q)^(-1)
N <- solve(diag(nrow(Q)) - Q)  # invert (I - Q)

# Expected number of steps to absorption from each transient state
t_to_default <- rowSums(N)  # sum of each row of N

# Convert credit chain to tidygraph for plotting
credit_graph <- as_tbl_graph(
  graph_from_adjacency_matrix(P10, mode = "directed", weighted = TRUE)
)

# Plot credit rating chain structure
ggraph(credit_graph, layout = "fr") +
  geom_edge_link(aes(width = weight), arrow = arrow(length = unit(4, 'pt')), alpha = 0.8) +
  geom_node_point(size = 5) +
  geom_node_text(aes(label = name), repel = TRUE) +
  ggtitle("Ex15 – Credit Rating Chain Structure") +
  theme_void()

# Prepare data frame for expected steps to default
df15 <- data.frame(
  Rating      = trans_states,          # starting rating
  ExpStepsToD = as.numeric(t_to_default) # expected steps until default
)

# Bar plot of expected steps to default by starting rating
ggplot(df15, aes(x = Rating, y = ExpStepsToD, fill = Rating)) +
  geom_col(show.legend = FALSE) +
  labs(
    title = "Ex15 – Expected Steps to Default by Starting Rating",
    x     = "Starting Rating",
    y     = "Expected Steps to Absorption"
  ) +
  theme_minimal()



###############################################################################
# EXAMPLE 01A — MLE FIT ON HISTORICAL WEATHER DATA
#
# 1) Simulate 500 historical observations of weather state
#    (Sunny / Cloudy / Rainy) with known transition probabilities.
# 2) Estimate the transition matrix via MLE with markovchainFit().
# 3) Compute the theoretical stationary distribution.
# 4) Compare theoretical π vs. the MLE estimate.
###############################################################################

library(markovchain)

## (a) Simulate “historical” data
set.seed(123)
weather_states <- c("Sunny", "Cloudy", "Rainy")

# True underlying model:
P_true <- matrix(
  c(0.7, 0.2, 0.1,
    0.3, 0.4, 0.3,
    0.2, 0.5, 0.3),
  byrow = TRUE, nrow = 3,
  dimnames = list(weather_states, weather_states)
)

obs_weather <- rmarkovchain(
  n      = 500,
  object = new("markovchain", states = weather_states,
               byrow = TRUE, transitionMatrix = P_true),
  t0     = "Sunny"
)

## (b) MLE fit
fit_weather <- markovchainFit(data = obs_weather, method = "mle")
mc_weather  <- fit_weather$estimate

## (c) Estimated matrix and stationary distribution
P_est   <- mc_weather@transitionMatrix
pi_true <- steadyStates(new("markovchain", transitionMatrix = P_true))[1, ]
pi_est  <- steadyStates(mc_weather)[1, ]

## (d) Print comparison
cat("Estimated transition matrix:\n")
print(round(P_est, 3))
cat("\nTrue vs. estimated stationary distribution:\n")
print(data.frame(
  State   = weather_states,
  Pi_true = round(pi_true, 3),
  Pi_est  = round(pi_est,  3)
))


###############################################################################
# EXAMPLE 02A — CUSTOMER LIFECYCLE (Active / Dormant / Churned)
###############################################################################

library(markovchain)

set.seed(42)
cust_states <- c("Active", "Dormant", "Churned")

P_true <- matrix(
  c(0.80, 0.15, 0.05,
    0.25, 0.60, 0.15,
    0.10, 0.10, 0.80),
  byrow = TRUE, nrow = 3,
  dimnames = list(cust_states, cust_states)
)

obs_cust <- rmarkovchain(
  n      = 600,
  object = new("markovchain", states = cust_states,
               byrow = TRUE, transitionMatrix = P_true),
  t0     = "Active"
)

fit_cust <- markovchainFit(data = obs_cust, method = "mle")
mc_cust  <- fit_cust$estimate

P_est <- mc_cust@transitionMatrix
pi_true <- steadyStates(new("markovchain", transitionMatrix = P_true))[1, ]
pi_est  <- steadyStates(mc_cust)[1, ]

cat("Estimated transition matrix (customers):\n")
print(round(P_est, 3))
cat("\nTrue vs. estimated stationary distribution:\n")
print(data.frame(State = cust_states,
                 Pi_true = round(pi_true, 3),
                 Pi_est  = round(pi_est,  3)))


###############################################################################
# EXAMPLE 03A — SUPPLY-CHAIN NODE STATUS
# States: Operating / Overloaded / Backlogged / Maintenance / Shutdown
###############################################################################

library(markovchain)

set.seed(707)
sc_states <- c("Operating", "Overloaded", "Backlogged",
               "Maintenance", "Shutdown")

# True 5 × 5 transition matrix
P_true <- matrix(
  c(0.78, 0.15, 0.05, 0.02, 0.00,
    0.35, 0.45, 0.15, 0.04, 0.01,
    0.25, 0.30, 0.35, 0.08, 0.02,
    0.50, 0.10, 0.05, 0.30, 0.05,
    0.00, 0.00, 0.00, 0.00, 1.00),
  byrow = TRUE, nrow = 5,
  dimnames = list(sc_states, sc_states)
)

# (a) Simulate 1 000 time-steps
obs_sc <- rmarkovchain(
  n      = 1000,
  object = new("markovchain", states = sc_states,
               byrow = TRUE, transitionMatrix = P_true),
  t0     = "Operating"
)

# (b) MLE fit
fit_sc <- markovchainFit(data = obs_sc, method = "mle")
mc_sc  <- fit_sc$estimate

# (c) Matrix & stationary distribution
P_est   <- mc_sc@transitionMatrix
pi_true <- steadyStates(new("markovchain", transitionMatrix = P_true))[1, ]
pi_est  <- steadyStates(mc_sc)[1, ]

# (d) Output
cat("Estimated transition matrix (supply-chain):\n")
print(round(P_est, 3))
cat("\nTrue vs. estimated stationary distribution:\n")
print(data.frame(State   = sc_states,
                 Pi_true = round(pi_true, 3),
                 Pi_est  = round(pi_est,  3)))



###############################################################################
# EXAMPLE 03A — SEIRD EPIDEMIC MODEL (Five States, Robust Comparison)
###############################################################################

library(markovchain)

## 1) Define the true transition matrix ---------------------------------------

set.seed(911)

states <- c("S", "E", "I", "R", "D")        # Susceptible, Exposed, …

P_true <- matrix(
  c(0.90, 0.08, 0.01, 0.01, 0.00,   # S
    0.00, 0.75, 0.20, 0.05, 0.00,   # E
    0.00, 0.00, 0.82, 0.15, 0.03,   # I
    0.00, 0.00, 0.00, 1.00, 0.00,   # R  (absorbing)
    0.00, 0.00, 0.00, 0.00, 1.00),  # D  (absorbing)
  nrow = 5, byrow = TRUE,
  dimnames = list(states, states)
)

mc_true <- new("markovchain", states = states,
               byrow = TRUE, transitionMatrix = P_true)

## 2) Simulate 2 000 “historical” observations -------------------------------

obs_epi <- rmarkovchain(
  n      = 2000,
  object = mc_true,
  t0     = "S"
)

## 3) Fit a Markov chain by maximum likelihood -------------------------------

fit_epi <- markovchainFit(
  data   = obs_epi,
  method = "mle"
)
mc_est <- fit_epi$estimate

## 4) Build comparable stationary (absorption-probability) vectors -----------

# helper: absorption probabilities from *any* starting state
absorb_probs_true <- absorptionProbabilities(mc_true)
absorb_probs_est  <- absorptionProbabilities(mc_est)

# long-run distribution given we started in S
pi_true <- setNames(rep(0, length(states)), states)
pi_true[colnames(absorb_probs_true)] <- absorb_probs_true["S", ]

pi_est  <- setNames(rep(0, length(states)), states)
pi_est[colnames(absorb_probs_est)]  <- absorb_probs_est["S", ]

## 5) Rebuild a full 5×5 estimated transition matrix for neat printing -------

P_est <- mc_est@transitionMatrix
P_est_full <- matrix(0,
                     nrow = length(states), ncol = length(states),
                     dimnames = list(states, states)
)
P_est_full[rownames(P_est), colnames(P_est)] <- P_est

## 6) Display results ---------------------------------------------------------

cat("Estimated transition matrix (rounded):\n")
print(round(P_est_full, 3))

cat("\nAbsorption probabilities starting from S (rounded):\n")
print(data.frame(
  State   = states,
  Pi_true = round(pi_true, 3),
  Pi_est  = round(pi_est,  3)
))
