import numpy as np
import pandas as pd

#Salih Yiğit Dönmez
#150230051

def filter_missingness(
    X_df: pd.DataFrame,
    y,
    iids,
    snp_names,
    drop_snp_missing: float,
    drop_ind_missing: float,
):
    # Function to filter the missing data
    # Input: X_df - pandas dataframe of shape (N, M)
    #        y - numpy array of shape (N,)
    #        iids - numpy array of shape (N,)
    #        snp_names - numpy array of shape (M,)
    #        drop_snp_missing - float
    #        drop_ind_missing - float
    # Output: X2 - pandas dataframe of shape (N, M)
    #         y2 - numpy array of shape (N,)
    #        iids2 - numpy array of shape (N,)
    #        snp_names2 - numpy array of shape (M,)

    #### STUDENT IMPLEMENTATION HERE ####

    snp_missing_ratio = X_df.isna().mean()
    valid_snp_mask = snp_missing_ratio <= drop_snp_missing
    
    X_df = X_df.loc[:, valid_snp_mask]
    snp_names2 = snp_names[valid_snp_mask.to_numpy()]

    ind_missing_ratio = X_df.isna().mean(axis=1)
    valid_ind_mask = ind_missing_ratio <= drop_ind_missing
    
    X2 = X_df.loc[valid_ind_mask].copy()
    y2 = y[valid_ind_mask.to_numpy()]
    iids2 = iids[valid_ind_mask.to_numpy()]

    ### STUDENT IMPLEMENTATION ENDS HERE ####

    return X2, y2, iids2, snp_names2


def mean_impute(X_df: pd.DataFrame) -> pd.DataFrame:
    # Function to impute the missing data
    # Input: X_df - pandas dataframe of shape (N, M)
    # Output: X_df - pandas dataframe of shape (N, M)
    # The missing data is imputed by the mean of the SNPs

    #### STUDENT IMPLEMENTATION HERE ####

    imputed_X_df = X_df.fillna(X_df.mean())

    ### STUDENT IMPLEMENTATION ENDS HERE ####

    return imputed_X_df


def center_matrix(X: np.ndarray):
    # Function to center the matrix
    # Input: X - numpy array of shape (N, M)
    # Output: X_c - numpy array of shape (N, M)
    #         mu - numpy array of shape (1, M)
    # Mean of the matrix is calculated and the matrix is centered by subtracting the mean

    #### STUDENT IMPLEMENTATION HERE ####

    mu = np.mean(X, axis=0, keepdims=True)
    X_c = X - mu

    ### STUDENT IMPLEMENTATION ENDS HERE ####

    return X_c, mu


def mean_impute_using_train(Xtr_df: pd.DataFrame, Xte_df: pd.DataFrame):

    # Function to impute the missing data using the training SNP means
    # Input: Xtr_df - pandas dataframe of shape (N, M)
    #        Xte_df - pandas dataframe of shape (N, M)
    # Output: Xtr_imp - pandas dataframe of shape (N, M)
    #        Xte_imp - pandas dataframe of shape (N, M)
    # The missing data is imputed by the mean of the SNPs
    # If a SNP is entirely missing in TRAIN, mean will be NaN => fill remaining NaNs with 0

    #### STUDENT IMPLEMENTATION HERE ####

    train_means = Xtr_df.mean()
    Xtr_imp = Xtr_df.fillna(train_means)
    Xte_imp = Xte_df.fillna(train_means)
    Xtr_imp = Xtr_imp.fillna(0)
    Xte_imp = Xte_imp.fillna(0)

    ### STUDENT IMPLEMENTATION ENDS HERE ####

    return Xtr_imp, Xte_imp


def center_apply(X: np.ndarray, mu: np.ndarray):
    # Function to apply the center to the matrix
    # Input: X - numpy array of shape (N, M)
    #        mu - numpy array of shape (1, M)
    # Output: X_c - numpy array of shape (N, M)
    # The matrix is centered by subtracting the mean

    #### STUDENT IMPLEMENTATION HERE ####

    X_c = X - mu

    ### STUDENT IMPLEMENTATION ENDS HERE ####
    return X_c
