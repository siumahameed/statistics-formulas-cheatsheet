# R Statistics Cookbook (Base R stats)
# Interactive equivalents: https://datatistics.app/calculators

# 1. Two-Sample Comparison & Assumptions
group_a <- c(78, 82, 75, 88, 91, 79, 84, 77, 85, 80)
group_b <- c(71, 69, 74, 72, 68, 75, 70, 73, 67, 71)

shapiro.test(group_a)
shapiro.test(group_b)
var.test(group_a, group_b)

t.test(group_a, group_b, var.equal = TRUE)   # Student's t-test
t.test(group_a, group_b, var.equal = FALSE)  # Welch's t-test (default)
wilcox.test(group_a, group_b)                # Mann-Whitney U

# 2. Paired Comparison
pre  <- c(70, 74, 68, 80, 75)
post <- c(78, 81, 74, 86, 82)
t.test(post, pre, paired = TRUE)
wilcox.test(post, pre, paired = TRUE)

# 3. One-Way ANOVA & Kruskal-Wallis
df <- data.frame(
  score = c(65, 68, 70, 63, 67, 74, 78, 72, 76, 75, 82, 85, 79, 88, 84),
  group = factor(rep(c("ctrl", "trt1", "trt2"), each = 5))
)
summary(aov(score ~ group, data = df))
kruskal.test(score ~ group, data = df)

# 4. Chi-Square Test of Independence
tbl <- matrix(c(34, 16, 18, 32), nrow = 2, byrow = TRUE)
chisq.test(tbl, correct = FALSE)
fisher.test(tbl)

# 5. Correlation & Linear Regression
x <- c(2, 4, 6, 8, 10, 12)
y <- c(52, 60, 65, 74, 80, 88)
cor.test(x, y, method = "pearson")
summary(lm(y ~ x))
