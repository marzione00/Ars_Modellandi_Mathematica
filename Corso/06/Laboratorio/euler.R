# Module 06. Run with Rscript euler.R or source the file in R.
# These routines use only base R. All data are illustrative.
euler <- function(rate, y0, h, n, heun = FALSE) {
  stopifnot(is.finite(h), h > 0, is.finite(n), n >= 0, n == floor(n))
  y <- numeric(n + 1)
  y[1] <- y0
  for (j in seq_len(n)) {
    t <- (j - 1) * h
    k <- rate(t, y[j])
    if (heun) k <- (k + rate(t + h, y[j] + h * k)) / 2
    y[j+1] <- y[j] + h * k
  }
  y
}
check_near <- function(x, y, tol = 1e-8) stopifnot(max(abs(x - y)) < tol)

# 01-16. Tangents, time dependence, stability and positivity.
lake <- function(t) 300 - 200 * exp(-0.4 * t)
balance <- function(t, y) 120 - 0.4 * y
census <- function(h) {
  n <- floor(12/h)
  j <- 0:n
  y <- euler(balance, 100, h, n)
  check_near(y, 300 - 200 * (1 - 0.4 * h)^j)
  data.frame(h, j, year = h*j, stock = y, exact = lake(h*j), computed_minus_exact = y-lake(h*j))
}
clocks <- do.call(rbind, lapply(c(1,4,5,6), census))
print(clocks, row.names = FALSE)
check_near(euler(function(t, y) t + y/5, -3, 1, 2), c(-3, -3.6, -3.32))
check_near((100 + 4*120) / 2.6, 223.0769230769)

# E14. Change the law and measure time in weeks.
second_lake <- function(h) {
  n <- round(3/h)
  stopifnot(h > 0, n >= 1, abs(n*h-3) < 1e-12)
  y <- tail(euler(function(t, y) 50-y, 20, h, n), 1)
  check_near(y, 50-30*(1-h)^n)
  data.frame(h, n, week_three = y, computed_minus_exact = y-(50-30*exp(-3)))
}
print(rbind(second_lake(.5),second_lake(1.5)), row.names = FALSE)

# 17-24. Fixed date, refinement, slope correction and an input switch.
error_budget <- function(h, n = 2) {
  stock <- euler(balance, 100, h, n)
  t <- (seq_len(n)-1)*h
  inherited <- (1-0.4*h)*(head(stock,-1)-lake(t))
  defect <- 200*exp(-0.4*t)*(0.4*h+expm1(-0.4*h))
  signed <- tail(stock,-1)-lake(t+h)
  check_near(inherited+defect, signed)
  data.frame(year = t+h, inherited, defect, computed_minus_exact = signed)
}
print(rbind(error_budget(1),error_budget(4)), row.names = FALSE)
restart <- lake(1)+balance(1,lake(1))
check_near(restart,300-120*exp(-.4))
check_near(228-restart,.6*(180-lake(1)))

# Reject grids that would silently move the reporting date.
step_count <- function(h, end = 4) {
  stopifnot(is.finite(h), h > 0, is.finite(end), end > 0)
  n <- round(end/h)
  stopifnot(n >= 1, abs(n*h-end) < 1e-12*end)
  n
}
refine <- function(h) {
  terminal <- function(step, heun = FALSE)
    tail(euler(balance, 100, step, step_count(step), heun), 1)
  full <- terminal(h)
  half <- terminal(h/2)
  order <- log2(abs((full-lake(4))/(half-lake(4))))
  data.frame(h, full, half, order, heun = terminal(h,TRUE), corrected = 2*half-full)
}
grid <- do.call(rbind, lapply(2^-(0:6), refine))
print(grid, row.names = FALSE)
check_near(grid$heun[1], 257.237248)
check_near(grid$corrected[1], 258.811136)
times <- c(0, 1, 1.5, 2)
check_near(sum(diff(times)*120*(head(times,-1)<1.5)),180)

# 25-27. Change the transfer only once, then apply both signs.
tanks <- function(h, volume = 100, x = 8, y = 2) {
  flux <- 10*h*(x/100-y/volume)
  c(x-flux, y+flux)
}
check_near(tanks(5), c(5,5))
check_near(tanks(12,200,10,0), c(-2,12))

# 28-30. Spring energy and the velocity-first invariant.
spring <- function(h, n, symplectic = FALSE) {
  x <- 1
  v <- 0
  for (j in seq_len(n)) {
    old <- v
    v <- v - 4*h*x
    x <- x + h*(if (symplectic) v else old)
    if (symplectic) check_near(v^2 + 4*x^2 - 4*h*x*v, 4)
  }
  x^2 + v^2/4
}
check_near(Mod(1+0.4*(-1+2i)), 1)
check_near(spring(0.1,50), 1.04^50)
print(c(forward = spring(0.1,50), velocity_first = spring(0.1,50,TRUE)))

# 31-32. Delayed feedback and a predator-prey invariant.
delayed <- function(tau, steps = 128, years = 36) {
  stopifnot(is.finite(steps), steps >= 1, steps == floor(steps),
            is.finite(years), years >= 0, years == floor(years))
  lag <- round(tau*steps)
  stopifnot(lag > 0, abs(lag-tau*steps) < 1e-10)
  x <- numeric(years*steps+1)
  x[1] <- 0.9
  for (j in seq_len(years*steps))
    x[j+1] <- x[j] + 0.6/steps*x[j]*(1-x[max(1,j-lag)])
  x
}
check_near(tail(delayed(3,256),1),0.8895293,1e-6)
H <- function(x,y) x + y - log(x*y)
stopifnot(H(1.2,1.02) > H(1.2,1))

# 33-37. Two different logistic scales.
weekly <- function(h)
  tail(euler(function(t,y) log(2)*y*(1-y/100),20,h,step_count(h)),1)
weekly_table <- function(h) {
  y <- euler(function(t,y) log(2)*y*(1-y/100),20,h,step_count(h))
  data.frame(h, week_two = y[step_count(h,2)+1], week_four = tail(y,1))
}
print(do.call(rbind, lapply(2^-(0:5), weekly_table)), row.names = FALSE)
check_near(weekly(.5),79.84943226989)
annual <- euler(function(t,u) u*(1-u),.25,1,4)
check_near(annual[5],.98997740424238)
check_near(3/16 - (11/32)*(21/32), -39/1024)

# Two updates at derivative -1. Compare step counts, keeping elapsed times visible.
returns <- function(start) {
  linear <- euler(function(t, y) .4*(1-y), start, 5, 2)
  logistic <- euler(function(t, y) y*(1-y), start, 2, 2)
  d <- start-1
  check_near(linear[3], start)
  check_near(logistic[3]-1, d*(1-8*d^2*(1+d)))
  rbind(linear, logistic)
}
print(returns(.8))
for (j in 80:120) {
  pair <- returns(j/100)
  if (j != 100) stopifnot(abs(pair[2,3]-1) < abs(pair[2,1]-1))
}
# Check the interpolated annual polygon on 400 test midpoints.
annual_errors <- function(h) {
  n <- step_count(h)
  stock <- euler(function(t, u) u*(1-u),.25,h,n)
  t <- ((0:399)+.5)/100
  i <- floor(t/h)
  u <- stock[i+1]+(t/h-i)*(stock[i+2]-stock[i+1])
  c(endpoint = 600*(stock[n+1]-1/(1+3*exp(-4))),
    peak = 600*max(abs(u-1/(1+3*exp(-t)))))
}
table_annual <- sapply(c(.5,.25,.125), annual_errors)
check_near(table_annual[2,],c(11.525594,5.648697,2.773319),1e-6)
print(table_annual)

# 38-40. Residual of two smooth trial curves.
residual <- function(t, squared = FALSE) {
  u <- 1/(1+3*exp(-t))
  w <- if (squared) .02*sin(pi*t)^2 else .032*sin(pi*t)
  dw <- if (squared) .02*pi*sin(2*pi*t) else .032*pi*cos(pi*t)
  u*(1-u) + dw - (u+w)*(1-u-w)
}
midpoints <- function(n) 4*((1:n)-.5)/n
check_near(max(abs(residual(0:4,TRUE))),0)
check_near(mean(residual(midpoints(400))^2),0.005021890)
check_near(mean(residual(midpoints(400),TRUE)^2),0.001967611)
cat("All R checks passed.\n")
