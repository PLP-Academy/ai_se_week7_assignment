"""
Utility functions for AI Ethics Fairness Analysis

This module contains helper functions for analyzing algorithmic bias
and computing fairness metrics in AI systems.
"""

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from typing import Tuple, Dict, Any


def load_compas_data(data_path: str = 'data/compas/') -> pd.DataFrame:
    """
    Load COMPAS dataset from specified path.
    
    Args:
        data_path (str): Path to directory containing COMPAS data files
        
    Returns:
        pd.DataFrame: Loaded COMPAS dataset
        
    Raises:
        FileNotFoundError: If data files are not found
    """
    import os
    import glob
    
    # Look for common COMPAS file names
    compas_files = glob.glob(os.path.join(data_path, '*.csv'))
    
    if not compas_files:
        raise FileNotFoundError(
            f"No CSV files found in {data_path}. "
            "Please download COMPAS dataset first."
        )
    
    # Load the first CSV file found
    df = pd.read_csv(compas_files[0])
    print(f"Loaded COMPAS dataset from: {compas_files[0]}")
    print(f"Dataset shape: {df.shape}")
    
    return df


def explore_dataset(df: pd.DataFrame) -> None:
    """
    Perform comprehensive exploration of the dataset.
    
    Args:
        df (pd.DataFrame): Dataset to explore
    """
    print("=" * 50)
    print("DATASET EXPLORATION")
    print("=" * 50)
    
    print(f"\nDataset Shape: {df.shape}")
    print(f"Memory Usage: {df.memory_usage(deep=True).sum() / 1024**2:.2f} MB")
    
    print(f"\nColumn Names and Types:")
    for col, dtype in df.dtypes.items():
        print(f"  {col}: {dtype}")
    
    print(f"\nMissing Data Summary:")
    missing = df.isnull().sum()
    missing_pct = (missing / len(df)) * 100
    missing_df = pd.DataFrame({
        'Missing Count': missing,
        'Missing Percentage': missing_pct
    }).sort_values('Missing Count', ascending=False)
    
    print(missing_df[missing_df['Missing Count'] > 0])
    
    print(f"\nUnique Values for Key Fields:")
    key_fields = ['race', 'sex', 'age_cat', 'c_charge_degree']
    for field in key_fields:
        if field in df.columns:
            unique_vals = df[field].nunique()
            print(f"  {field}: {unique_vals} unique values")
            if unique_vals <= 10:  # Show values if not too many
                print(f"    Values: {df[field].unique()}")


def compute_fairness_metrics(df: pd.DataFrame, 
                           outcome_col: str = 'two_year_recid',
                           protected_attr: str = 'race') -> Dict[str, float]:
    """
    Compute basic fairness metrics for binary classification.
    
    Args:
        df (pd.DataFrame): Dataset with outcomes and protected attributes
        outcome_col (str): Name of outcome column (1 = positive outcome)
        protected_attr (str): Name of protected attribute column
        
    Returns:
        Dict[str, float]: Dictionary of fairness metrics
    """
    from sklearn.metrics import confusion_matrix
    
    metrics = {}
    
    # Group by protected attribute
    groups = df.groupby(protected_attr)
    
    # Compute metrics for each group
    group_metrics = {}
    for group_name, group_data in groups:
        if len(group_data) == 0:
            continue
            
        y_true = group_data[outcome_col]
        
        # For now, assume perfect prediction (placeholder)
        # In real implementation, this would use model predictions
        y_pred = y_true  # Placeholder - replace with actual predictions
        
        tn, fp, fn, tp = confusion_matrix(y_true, y_pred).ravel()
        
        group_metrics[group_name] = {
            'tp': tp, 'tn': tn, 'fp': fp, 'fn': fn,
            'total': len(group_data),
            'positive_rate': (tp + fn) / len(group_data),
            'accuracy': (tp + tn) / len(group_data) if len(group_data) > 0 else 0
        }
    
    # Calculate disparities
    if len(group_metrics) >= 2:
        groups_list = list(group_metrics.keys())
        
        # Disparate Impact Ratio (using first group as reference)
        ref_group = groups_list[0]
        ref_positive_rate = group_metrics[ref_group]['positive_rate']
        
        for group in groups_list[1:]:
            other_positive_rate = group_metrics[group]['positive_rate']
            metrics[f'disparate_impact_{group}_vs_{ref_group}'] = (
                other_positive_rate / ref_positive_rate 
                if ref_positive_rate > 0 else 0
            )
    
    return metrics


def create_visualizations(df: pd.DataFrame, 
                         outcome_col: str = 'two_year_recid',
                         protected_attr: str = 'race') -> None:
    """
    Create fairness-related visualizations.
    
    Args:
        df (pd.DataFrame): Dataset to visualize
        outcome_col (str): Name of outcome column
        protected_attr (str): Name of protected attribute column
    """
    fig, axes = plt.subplots(2, 2, figsize=(15, 12))
    fig.suptitle('COMPAS Fairness Analysis Visualizations', fontsize=16)
    
    # 1. Outcome distribution by protected attribute
    if protected_attr in df.columns and outcome_col in df.columns:
        outcome_by_group = pd.crosstab(df[protected_attr], df[outcome_col], normalize='index')
        outcome_by_group.plot(kind='bar', ax=axes[0,0], rot=45)
        axes[0,0].set_title('Outcome Rate by Group')
        axes[0,0].set_ylabel('Proportion')
        axes[0,0].legend(['No Recidivism', 'Recidivism'])
    
    # 2. Group size comparison
    if protected_attr in df.columns:
        group_counts = df[protected_attr].value_counts()
        group_counts.plot(kind='bar', ax=axes[0,1], color='skyblue')
        axes[0,1].set_title('Sample Size by Group')
        axes[0,1].set_ylabel('Count')
        axes[0,1].tick_params(axis='x', rotation=45)
    
    # 3. Age distribution by outcome
    if 'age' in df.columns and outcome_col in df.columns:
        for outcome in df[outcome_col].unique():
            subset = df[df[outcome_col] == outcome]
            axes[1,0].hist(subset['age'], alpha=0.7, label=f'Outcome {outcome}', bins=20)
        axes[1,0].set_title('Age Distribution by Outcome')
        axes[1,0].set_xlabel('Age')
        axes[1,0].set_ylabel('Frequency')
        axes[1,0].legend()
    
    # 4. Risk score distribution (if available)
    score_cols = [col for col in df.columns if 'score' in col.lower() or 'risk' in col.lower()]
    if score_cols:
        score_col = score_cols[0]
        df[score_col].hist(bins=30, ax=axes[1,1], alpha=0.7)
        axes[1,1].set_title(f'Distribution of {score_col}')
        axes[1,1].set_xlabel(score_col)
        axes[1,1].set_ylabel('Frequency')
    
    plt.tight_layout()
    plt.show()


def save_results_summary(metrics: Dict[str, float], 
                        output_path: str = 'docs/fairness_results.txt') -> None:
    """
    Save fairness metrics summary to file.
    
    Args:
        metrics (Dict[str, float]): Computed fairness metrics
        output_path (str): Path to save summary
    """
    with open(output_path, 'w') as f:
        f.write("COMPAS Fairness Analysis Summary\n")
        f.write("=" * 40 + "\n\n")
        
        for metric_name, value in metrics.items():
            f.write(f"{metric_name}: {value:.4f}\n")
        
        f.write(f"\nGenerated on: {pd.Timestamp.now()}\n")
    
    print(f"Results saved to: {output_path}")


if __name__ == "__main__":
    # Example usage
    print("AI Ethics Fairness Analysis Helpers")
    print("This module provides utilities for bias detection and fairness analysis.")
    print("\nKey functions:")
    print("- load_compas_data(): Load COMPAS dataset safely")
    print("- explore_dataset(): Comprehensive data exploration")
    print("- compute_fairness_metrics(): Calculate fairness metrics")
    print("- create_visualizations(): Generate bias visualization plots")
    print("- save_results_summary(): Save analysis results")