import numpy as np
import pandas as pd

#Salih Yiğit Dönmez
#150230051

def pca_correlated_snp_scores(V: np.ndarray, k: int) -> np.ndarray:
    # Function to calculate the PCA-correlated SNP scores
    # Input: V - numpy array of shape (M, M)
    #        k - integer
    # Output: scores - numpy array of shape (M,)
    # The scores are calculated by summing the squares of the eigenvectors for the top k principal components

    #### STUDENT IMPLEMENTATION HERE ####

    scores = np.sum(V[:, :k]**2, axis=1)

    ### STUDENT IMPLEMENTATION ENDS HERE ####
    return scores


def select_top_snps(snp_names: np.ndarray, snp_scores: np.ndarray, top_k: int = 200):
    # Function to select the top SNPs
    # Input: snp_names - numpy array of shape (M,)
    #        snp_scores - numpy array of shape (M,)
    #        top_k - integer
    # Output: DataFrame with SNP names, scores and ranks

    #### STUDENT IMPLEMENTATION HERE ####

    df = pd.DataFrame({
        'SNP_Name': snp_names,
        'Score': snp_scores
    })
    
    df_sorted = df.sort_values(by='Score', ascending=False)
    top_snps_df = df_sorted.head(top_k).copy()
    top_snps_df['Rank'] = np.arange(1, len(top_snps_df) + 1)
    top_snps_df = top_snps_df.reset_index(drop=True)

    ### STUDENT IMPLEMENTATION ENDS HERE ####
    return top_snps_df
