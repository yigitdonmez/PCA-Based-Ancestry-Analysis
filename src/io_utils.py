from pathlib import Path
import pandas as pd
import numpy as np

#Salih Yiğit Dönmez
#150230051

def load_dataset(data_dir: Path, geno_file: str, lab_file: str):
    # Function to load the dataset from the data directory
    # Input: data_dir - path to the data directory
    #        geno_file - name of the genotype file
    #        lab_file - name of the label file
    # Output: X_df - pandas dataframe of shape (N, M)
    #         y - numpy array of shape (N,)
    #         iids - numpy array of shape (N,)
    #         snp_names - numpy array of shape (M,)

    #### STUDENT IMPLEMENTATION HERE ####

    geno_path = data_dir / geno_file
    lab_path = data_dir / lab_file

    genotypes_df = pd.read_csv(geno_path)
    labels_df = pd.read_csv(lab_path)
    
    merged_df = pd.merge(genotypes_df, labels_df, on='IID', how='inner')

    genotype_columns = merged_df.drop(columns=['IID', 'POP']).columns
    X_df = merged_df[genotype_columns]

    y = merged_df['POP'].to_numpy()
    iids = merged_df['IID'].to_numpy()
    snp_names = genotype_columns.to_numpy()

    ### STUDENT IMPLEMENTATION ENDS HERE ####

    return X_df, y, iids, snp_names
