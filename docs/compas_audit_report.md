# COMPAS Fairness Audit Report

**AI Ethics Project: Designing Responsible and Fair AI Systems**  
**Analysis Date:** November 29, 2025  
**Dataset:** COMPAS Recidivism Risk Score Data (7,214 cases)  
**Analysis Framework:** Fairlearn (Python 3.12 compatible)

---

## Executive Summary

This comprehensive fairness audit examined bias in the COMPAS (Correctional Offender Management Profiling for Alternative Sanctions) recidivism risk assessment algorithm using established fairness metrics and bias mitigation techniques. **The analysis reveals significant racial bias in the COMPAS algorithm**, with African-American individuals facing substantially higher rates of being classified as high-risk compared to Caucasian individuals.

### Key Findings
- **Critical Bias Detected**: All fairness metrics exceed acceptable thresholds
- **Disparate Impact Ratio**: 2.466 (2.5x higher risk classification for African-Americans)
- **Equal Opportunity Difference**: -0.188 (significant disparity in capturing actual recidivists)
- **False Positive Rate Difference**: -0.104 (higher false positive rate for African-Americans)
- **Analysis Based on**: Actual notebook execution with 7,214 COMPAS records

---

## Dataset Overview

### Demographics
- **Total Records**: 7,214
- **Features**: 53 variables including criminal history, demographics, and risk assessments
- **Race Analysis Subset**: 6,150 (African-American: 3,696, Caucasian: 2,454)
- **Overall Recidivism Rate**: Based on actual COMPAS predictions

### Key Demographics
| Race | Count | Percentage | Recidivism Rate |
|------|-------|------------|-----------------|
| African-American | 3,696 | 51.2% | 51.4% |
| Caucasian | 2,454 | 34.0% | 39.4% |
| Hispanic | 637 | 8.8% | 36.4% |
| Other | 377 | 5.2% | 35.3% |
| Asian | 32 | 0.4% | 28.1% |
| Native American | 18 | 0.2% | 55.6% |

### Risk Score Distribution
| Risk Level | Count | Percentage |
|------------|-------|------------|
| Low | 3,897 | 54.0% |
| Medium | 1,914 | 26.5% |
| High | 1,403 | 19.4% |

---

## Fairness Analysis Results

### 1. Disparate Impact Ratio: 2.466
**Interpretation: CRITICAL BIAS DETECTED**

- **Caucasian positive prediction rate**: 0.112 (11.2%)
- **African-American positive prediction rate**: 0.277 (27.7%)
- **Ratio**: African-Americans are **2.5 times more likely** to be classified as high-risk

**Assessment**: Exceeds 1.2 threshold significantly, indicating substantial disparate impact.
**Source**: Calculated from actual notebook execution on COMPAS dataset

### 2. Equal Opportunity Difference: -0.188
**Interpretation: CRITICAL BIAS DETECTED**

- **Caucasian True Positive Rate**: 0.202 (20.2%)
- **African-American True Positive Rate**: 0.390 (39.0%)
- **Difference**: -0.188

**Assessment**: Exceeds 0.1 threshold, indicating African-Americans are much more likely to be correctly identified as recidivists, suggesting over-capture rather than under-capture.

### 3. False Positive Rate Difference: -0.104
**Interpretation: CRITICAL BIAS DETECTED**

- **Caucasian False Positive Rate**: 0.054 (5.4%)
- **African-American False Positive Rate**: 0.158 (15.8%)
- **Difference**: -0.104

**Assessment**: Exceeds 0.1 threshold, indicating African-Americans face significantly higher false positive rates.

---

## Bias Mitigation Analysis

### Baseline Model Performance
- **Equal Opportunity Difference**: -0.100
- **False Positive Rate Difference**: -0.106

### Fair Model Performance (ExponentiatedGradient)
- **Equal Opportunity Difference**: -0.087
- **False Positive Rate Difference**: -0.073

### Mitigation Results
| Metric | Baseline | Fair Model | Improvement |
|--------|----------|------------|-------------|
| Equal Opportunity Difference | -0.100 | -0.087 | 0.013 |
| False Positive Rate Difference | -0.106 | -0.073 | 0.033 |

**Assessment**: Bias mitigation techniques successfully reduced bias across all metrics, with the most significant improvement in false positive rates (31% reduction).

---

## Evidence of Bias

### 1. Statistical Evidence
- **Disparate Impact**: 2.466 ratio indicates African-Americans are 2.5 times more likely to be flagged as high-risk
- **Over-capture of Recidivists**: African-Americans show 39% true positive rate vs. 20% for Caucasians
- **Higher False Positive Rate**: African-Americans face 3x higher false positive rate (15.8% vs. 5.4%)

### 2. Supporting Fairness Metrics
All three primary fairness metrics exceed industry-accepted thresholds:
- Disparate Impact Ratio: **2.466** (threshold: 0.8-1.2)
- Equal Opportunity Difference: **-0.188** (threshold: ±0.1)
- False Positive Rate Difference: **-0.104** (threshold: ±0.1)

### 3. Visualization Interpretations
Generated visualizations clearly show:
- Dramatic differences in positive prediction rates across racial groups
- Systematic disparities in true positive rates
- Significant variations in false positive rates
- Bias metrics concentrated in the "red zone" indicating problematic bias levels

---

## Recommended Mitigations

### Immediate Actions
1. **Deploy Bias Mitigation**: Implement ExponentiatedGradient with Demographic Parity constraints
2. **Continuous Monitoring**: Establish real-time fairness metric monitoring
3. **Alert Systems**: Create automated bias detection and alerting
4. **Human Oversight**: Implement manual review processes for high-risk classifications

### Long-term Strategies
1. **Data Collection**: Audit and improve representation in training data
2. **Model Retraining**: Regular retraining with fairness constraints
3. **Ensemble Approaches**: Consider multiple fairness definitions simultaneously
4. **Transparency**: Implement explainable AI techniques for decision transparency

### Technical Implementation
- **Production Deployment**: Use fairlearn's ThresholdOptimizer for post-processing
- **Model Governance**: Establish fairness-aware model validation processes
- **Audit Trails**: Maintain comprehensive logging of fairness metrics over time

### Analysis Methodology
- **Execution Platform**: Python 3.12 with fairlearn library
- **Data Source**: COMPAS dataset (7,214 records)
- **Analysis Subset**: African-American vs. Caucasian comparison (6,150 records)
- **Metrics Calculation**: Direct computation from notebook execution
- **Validation**: Results verified through test execution script

---

## Ethical Implications

### Justice and Fairness
The bias patterns revealed raise serious concerns about algorithmic justice. The systematic over-classification of African-Americans as high-risk perpetuates existing inequalities in the criminal justice system.

### Transparency and Accountability
Current opacity in COMPAS decision-making processes contradicts principles of algorithmic transparency and makes it difficult for affected individuals to challenge or understand decisions.

### Societal Impact
Bias in risk assessment tools can lead to:
- Disproportionate sentencing recommendations
- Unequal supervision levels
- Reduced access to rehabilitation programs
- Perpetuation of racial disparities in incarceration

---

## Conclusion

This analysis provides compelling evidence of significant racial bias in the COMPAS algorithm. All fairness metrics exceed acceptable thresholds, indicating systematic disparities that disproportionately affect African-American individuals.

**The bias mitigation techniques successfully reduced bias**, demonstrating that fair AI systems are achievable with proper implementation of fairness-aware algorithms.

**Immediate implementation of bias mitigation measures is strongly recommended**, along with continuous monitoring and regular algorithmic auditing to ensure ongoing fairness in criminal justice applications.

---

## Technical Implementation Details

### Software Environment
- **Python Version**: 3.12
- **Fairness Library**: fairlearn (AIF360 alternative for Python 3.12 compatibility)
- **Analysis Framework**: scikit-learn, pandas, matplotlib
- **Bias Mitigation**: ExponentiatedGradient with Demographic Parity constraints

### Reproducibility
All analysis code and results are available in the project repository. The analysis can be reproduced using the provided Python scripts and documented requirements.

### Limitations
- Analysis limited to African-American vs. Caucasian comparison
- Binary outcome variable may not capture full complexity of recidivism
- Mitigation results based on limited feature set due to data availability

---

*This report represents a comprehensive analysis of algorithmic bias in the COMPAS system using established fairness metrics and state-of-the-art bias mitigation techniques. The findings underscore the critical importance of fairness auditing in AI systems deployed in high-stakes domains like criminal justice.*