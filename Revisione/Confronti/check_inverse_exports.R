# Base R. Run from the repository root or pass a prepared site as the argument.
args <- commandArgs(trailingOnly=TRUE)
root <- if (length(args)) args[1] else "."
lab <- file.path(root,"Corso","08","Laboratorio")
runs <- read.csv(file.path(lab,"runs.csv"))
p <- read.csv(file.path(lab,"predictions.csv"))
e <- read.csv(file.path(lab,"errors.csv"))
near <- function(x,y,tol=1e-10) {
  stopifnot(length(x)==length(y), all(is.finite(x)), all(is.finite(y)), max(abs(x-y))<=tol)
}
opt <- function(label){
  pool <- subset(runs,case==label)
  stopifnot(nrow(pool)==5, setequal(pool$seed,c(11,23,37,47,59)))
  pool[which.min(pool$loss),]
}
value <- function(t,row){
  weights <- as.numeric(row[1,paste0("w",1:3)])
  slopes <- as.numeric(row[1,paste0("a",1:3)])
  bias <- as.numeric(row[1,paste0("b",1:3)])
  z <- sweep(outer(t/2-1,slopes),2,bias,"+")
  as.vector(row$c+tanh(z)%*%weights)
}

# Reconstruct the four fits from the outer observations.
t <- c(1,3)
z <- c(282,518)
l <- qlogis(z/600)
o <- qlogis(1/4)
free <- lm(l~t)
fixed <- lm(I(l-o)~t+0)
score <- function(rate) {
  x <- 600*plogis(o+rate*t)
  sum((x-z)*t*x*(1-x/600))
}
r <- uniroot(score,c(.5,1.5),tol=1e-14)$root
omit <- opt("omit2")
rates <- c(coef(free)[2],coef(fixed),r,omit$rate)
starts <- c(600*plogis(coef(free)[1]),150,150,600*value(0,omit))
est <- 600*c(plogis(coef(free)[1]+2*rates[1]),plogis(o+2*rates[2:3]),value(2,omit))
stopifnot(nrow(p)==4,all(p$observed_year2_fish==432), p$seed[4]==omit$seed,p$nfev[4]==1500,p$status[4]==0,
          all(p$method==c("log_odds","log_odds","counts","network")),all(p$initial_rule==c("free","fixed","fixed","penalised")))
near(p$loss[4],omit$loss,1e-16)
stopifnot(all(is.na(p[1:3,c("seed","loss","nfev","status")])))
near(p$initial_fish,starts)
near(p$rate_per_year,rates)
near(p$prediction_year2_fish,est)
near(p$prediction_minus_observed_fish,est-432)
print(data.frame(start=starts,rate=rates,estimate=est,error=est-432),digits=11,row.names=FALSE)

# The second export uses the full fit, including the middle observation.
joint <- opt("joint")
e <- e[order(e$year),]
t <- sort(c(seq(1,799,by=2)/200,2))
near(e$year,t,1e-14)
stopifnot(nrow(e)==401,all(e$sample==ifelse(t==2,"exercise_29","grid")),all(e$seed==joint$seed),all(e$rate_per_year==joint$rate))
trial <- value(t,joint)
# Complex step avoids differencing two nearly equal stock estimates.
slope <- Im(value(t+1e-16i,joint))/1e-16
n <- 600*trial
f <- 600*plogis(o+joint$rate*t)
g <- 600*plogis(o+t)
near(e$network_fish,n)
near(e$law_fitted_rate_fish,f)
near(e$law_rate_one_fish,g)
near(e$curve_error_fish,n-f)
near(e$rate_error_fish,f-g)
near(e$total_error_fish,n-g)
near(e$fraction_residual_per_year,slope-joint$rate*trial*(1-trial),1e-12)
stopifnot(t[which.max(abs(n-g))]==1.985,t[which.max(abs(e$fraction_residual_per_year))]==2.555)
cat('400 separate dates and Exercise 29 checked. Residual max discrepancy',max(abs(e$fraction_residual_per_year-(slope-joint$rate*trial*(1-trial)))),'\n')
