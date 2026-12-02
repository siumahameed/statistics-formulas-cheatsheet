# Regression, Correlation & Residual Diagnostics

---

## 1. Correlation: Pearson *r* vs. Spearman $\rho$

| Metric | Formula / Basis | Best For | Calculator |
| --- | --- | --- | --- |
| **Pearson's *r*** | $r = \frac{\sum (x_i - \bar{x})(y_i - \bar{y})}{\sqrt{\sum (x_i - \bar{x})^2 \sum (y_i - \bar{y})^2}}$ | Linear relationships between continuous normal variables | [Correlation Calculator](https://datatistics.app/calculators/correlation) |
| **Spearman's $\rho$** | Pearson *r* computed on ranked values | Monotonic relationships, ordinal scales, or outliers | [Correlation Calculator](https://datatistics.app/calculators/correlation) |

---

## 2. Linear Regression (OLS)

$$\hat{y} = b_0 + b_1 x_1 + b_2 x_2 + \dots + b_k x_k$$

- **Coefficient of Determination ($R^2$):** Proportion of variance in $y$ explained by the model: $R^2 = 1 - \frac{SS_{\text{res}}}{SS_{\text{tot}}}$.
- **Adjusted $R^2$:** Penalizes adding uninformative predictors: $R^2_{\text{adj}} = 1 - \frac{(1 - R^2)(n - 1)}{n - k - 1}$.
- Interactive tools: [Linear Regression](https://datatistics.app/calculators/regression) · [Multiple Regression](https://datatistics.app/calculators/multiple-regression) · [R-Squared Calculator](https://datatistics.app/calculators/r-squared)

### OLS Diagnostic Checklist
1. **Linearity:** Residuals vs. Fitted plot shows no curved pattern.
2. **Independence of Residuals (Autocorrelation):** Check **Durbin-Watson ($DW$)** statistic ($DW \approx 2.0$ indicates no first-order autocorrelation; $< 1.5$ or $> 2.5$ warrants investigation).
   - Tool: [Durbin-Watson Calculator](https://datatistics.app/calculators/durbin-watson)
3. **Homoscedasticity:** Residual spread stays roughly constant across fitted values.
4. **Normality of Residuals:** Q-Q plot of residuals approximates a straight line.
5. **Multicollinearity (Multiple Regression):** Variance Inflation Factor ($\text{VIF} < 5$ or $< 10$).

---

## 3. Binary Logistic Regression

Models log-odds of a binary event $P(Y = 1)$:
$$\ln\left(\frac{p}{1 - p}\right) = b_0 + b_1 x_1 + \dots + b_k x_k, \quad \text{Odds Ratio} = e^{b_j}$$

- Tool: [Logistic Regression Calculator](https://datatistics.app/calculators/logistic-regression)
