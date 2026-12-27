# Module 07. Run with Rscript Laboratorio/markov.R. Only base R and stats.
# All matrices have origins in rows. States in R are indexed from 1.
# A trajectory includes its initial state. Each dataset is illustrative.
set.seed(2025)
WEATHER <- matrix(c(
    0.7, 0.2, 0.1,
    0.3, 0.4, 0.3,
    0.2, 0.5, 0.3), nrow=3, byrow=TRUE)
CREDIT <- matrix(c(
    0.9, 0.08, 0.01, 0, 0, 0, 0, 0.01,
    0.02, 0.88, 0.07, 0.02, 0, 0, 0, 0.01,
    0, 0.03, 0.85, 0.08, 0.03, 0, 0, 0.01,
    0, 0, 0.05, 0.8, 0.1, 0.03, 0.01, 0.01,
    0, 0, 0, 0.1, 0.75, 0.1, 0.04, 0.01,
    0, 0, 0, 0, 0.1, 0.7, 0.1, 0.1,
    0, 0, 0, 0, 0, 0.15, 0.6, 0.25,
    0, 0, 0, 0, 0, 0, 0, 1), nrow=8, byrow=TRUE)
CYCLE <- matrix(c(
    0.85, 0.1, 0.05, 0,
    0, 0, 1, 0,
    0.3, 0, 0, 0.7,
    1, 0, 0, 0), nrow=4, byrow=TRUE)
LOYALTY <- matrix(c(
    0.5, 0.3, 0.1, 0.1,
    0.1, 0.4, 0.4, 0.1,
    0.1, 0.1, 0.7, 0.1,
    0.2, 0, 0, 0.8), nrow=4, byrow=TRUE)
FX <- matrix(c(
    0.8, 0.15, 0.05,
    0.1, 0.75, 0.15,
    0.05, 0.1, 0.85), nrow=3, byrow=TRUE)
CUSTOMERS <- matrix(c(
    0.8, 0.15, 0.05,
    0.25, 0.6, 0.15,
    0.1, 0.1, 0.8), nrow=3, byrow=TRUE)
SUPPLY <- matrix(c(
    0.78, 0.15, 0.05, 0.02, 0,
    0.35, 0.45, 0.15, 0.04, 0.01,
    0.25, 0.3, 0.35, 0.08, 0.02,
    0.5, 0.1, 0.05, 0.3, 0.05,
    0, 0, 0, 0, 1), nrow=5, byrow=TRUE)
FIVE <- matrix(c(
    0.9, 0.08, 0.01, 0.01, 0,
    0, 0.75, 0.2, 0.05, 0,
    0, 0, 0.82, 0.15, 0.03,
    0, 0, 0, 1, 0,
    0, 0, 0, 0, 1), nrow=5, byrow=TRUE)

say <- function(i, label, values) {
  cat(sprintf("%02d %s", i, label), round(values, 6), "\n")
}
walk <- function(P, steps, initial=1L, stop.at=integer()) {
  path <- integer(steps+1L)
  path[1] <- initial
  for (i in seq_len(steps)) {
    if (path[i] %in% stop.at) return(path[seq_len(i)])
    path[i+1L] <- sample.int(nrow(P), 1, prob=P[path[i], ])
  }
  path
}
after <- function(P, n, initial=1L) {
  u <- diag(nrow(P))[initial, ]
  for (i in seq_len(n)) u <- as.vector(u %*% P)
  u
}
fit <- function(paths, n) {
  # Count only transitions observed within a path. Unvisited rows are NA.
  counts <- matrix(0, n, n)
  for (x in paths) {
    origin <- head(x, -1L)
    target <- tail(x, -1L)
    counts <- counts + matrix(tabulate(origin+n*(target-1L), n*n), n, n)
  }
  totals <- rowSums(counts)
  totals[totals==0] <- NA
  counts/totals
}
for (P in list(WEATHER, CREDIT, CYCLE, LOYALTY, FX, CUSTOMERS, SUPPLY, FIVE)) {
  stopifnot(min(P)>=0, max(abs(rowSums(P)-1))<1e-12)
}
say(1, "Weather, empirical shares", tabulate(walk(WEATHER,100)[-1],3)/100)
game <- (abs(outer(0:10, 0:10, "-")) == 1)/2
game[c(1,11), ] <- diag(11)[c(1,11), ]
say(2, "Fair game, path", walk(game,50,6,c(1,11))-1)
win <- solve(diag(9)-game[2:10,2:10],game[2:10,11])
stopifnot(max(abs(win-(1:9)/10)) < 1e-12)
say(3, "Win probability", c(0,win,1))
# 4. A queue of capacity five. At capacity, arrivals leave the count unchanged.
time <- 0
queue <- 0
repeat {
  k <- tail(queue,1)
  rates <- c(.8*(k<5),as.numeric(k>0))
  time <- time+rexp(1,sum(rates))
  if (time>20) break
  queue <- c(queue,k+sample(c(1,-1),1,prob=rates))
}
say(4, "Queue, successive states", queue)
# 5. The archival example refers to an external matrix. Substitute a synthetic
# record of four abstract symbols. Adjacent pairs share the middle symbol.
symbols <- sample.int(4,1000,replace=TRUE)-1L
pairs <- 1+4*head(symbols,-1)+tail(symbols,-1)
say(5, "Pair process, departures from 00", fit(list(pairs),16)[1,1:4])
say(6, "Weather reward", sum(c(1,.5,0)[walk(WEATHER,200)[-1]]))
say(7, "Weather, day 50", after(WEATHER,50))
random <- matrix(runif(25),5,5)
say(8, "Five states, day 100", after(random/rowSums(random),100))
iid <- matrix(c(.5,.3,.2),3,3,byrow=TRUE)
say(9, "Independent weather draws, fitted row", fit(list(walk(iid,299)),3)[1, ])
say(10, "Default by year five", sapply(1:7,function(i) after(CREDIT,5,i)[8]))
cycle.path <- walk(CYCLE,500)[-1]
say(11, "Business cycle, visits", tabulate(cycle.path[1:200],4))
say(12, "Loyalty at month 12", after(LOYALTY,12))
say(13, "Exchange regimes, fitted row", fit(list(walk(FX,1000)),3)[1, ])
say(14, "Compounded index", 100*prod(1+c(.03,.01,-.02,0)[cycle.path]))
say(15, "Years to default", solve(diag(7)-CREDIT[1:7,1:7],rep(1,7)))
say(16, "Simulated weather, fitted row", fit(list(walk(WEATHER,500)),3)[1, ])
say(17, "Customer states, fitted row", fit(list(walk(CUSTOMERS,600)),3)[1, ])
for (i in 18:19) {
  P <- if (i==18) SUPPLY else FIVE
  k <- if (i==18) 4 else 3
  absorbing <- (k+1):nrow(P)
  paths <- replicate(2000, walk(P,2000,1,absorbing), simplify=FALSE)
  final <- sapply(paths,tail,1)
  exact <- solve(diag(k)-P[1:k,1:k],P[1:k,absorbing,drop=FALSE])[1, ]
  empirical <- sapply(absorbing,function(j) mean(final==j))
  stopifnot(all(final>k),max(abs(empirical-exact))<.04)
  say(i, "First fitted row, exact and empirical outcomes",
      c(fit(paths,nrow(P))[1, ],exact,empirical))
}

# The lake calculation uses spectral decomposition of the killed generator.
# Python uses uniformisation. Compare the two at all six settings.
lake <- function(closed, fixed, t=12) {
  W <- matrix(c(0,1,1,1, 1,0,1,1, 1,1,0,0, 1,1,0,0),4,4)
  if (closed=="AB") W[1,2] <- W[2,1] <- 0
  if (closed=="AD") W[1,4] <- W[4,1] <- 0
  P <- W/rowSums(W)
  Q <- (P-diag(4)) * (if (fixed) 1/3 else rowSums(W)/6)
  K <- Q[1:3,1:3]
  ev <- eigen(K)
  surv <- (ev$vectors %*% (exp(t*ev$values)*solve(ev$vectors,rep(1,3))))[3]
  c(solve(diag(3)-P[1:3,1:3],rep(1,3))[3],solve(-K,rep(1,3))[3],1-Re(surv))
}
csv <- if (file.exists("Laboratorio/channels.csv")) "Laboratorio/channels.csv" else "channels.csv"
tab <- read.csv(csv)
for (i in seq_len(nrow(tab))) {
  row <- tab[i, ]
  result <- lake(row$closed_channel, row$clock=="per_fish")
  stopifnot(max(abs(result-as.numeric(row[3:5]))) < 1e-9)
  cat(row$closed_channel,row$clock,result,"\n")
}
for (t in c(3,4)) {
  a <- t-2
  p <- exp(-.2*t)-exp(-.6*t)
  q <- ((exp(-.2*a)-exp(-.2*t))/.2-(exp(-.6*a)-exp(-.6*t))/.6)/2
  k <- 0:600
  tie <- sum(dbinom(k,600,p)*dbinom(k,600,q))
  win <- sum(pbinom(k-1,600,p)*dbinom(k,600,q))
  cat("Year",t,"batch / tie / stream",1-win-tie,tie,win,"\n")
}
stopifnot(abs(win-.73685527047)<1e-9)
for (extra in c(FALSE,TRUE)) {
  P <- rbind(c(0,.5,.5,0),c(0,0,1,0),c(1,0,0,0),rep(.25,4))
  if (extra) P[3, ] <- c(.5,0,0,.5)
  rank <- solve(diag(4)-.85*t(P),rep(.15/4,4))
  stopifnot(abs(sum(rank)-1)<1e-12)
  cat(if (extra) "Added C-D" else "PageRank",rank,"\n")
}
# Linear birth and death. The probability for n founders is the nth power.
extinction <- function(t,n,b,d) {
  if (b==d) return((b*t/(1+b*t))^n)
  (d*(1-exp(-(b-d)*t))/(b-d*exp(-(b-d)*t)))^n
}
stopifnot(extinction(2,1,.5,.5)==.5)
cat("Extinct by year six",extinction(6,5,.6,.4),"\n")
