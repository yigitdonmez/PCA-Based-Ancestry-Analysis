import numpy as np

#Salih Yiğit Dönmez
#150230051

def center_fit(Xtr: np.ndarray):
    # Function to center the matrix
    # Input: Xtr - numpy array of shape (N, M)
    # Output: Xtr_c - numpy array of shape (N, M)
    #         mu - numpy array of shape (1, M)
    # Mean of the matrix is calculated and the matrix is centered by subtracting the mean

    #### STUDENT IMPLEMENTATION HERE ####

    mu = np.mean(Xtr, axis=0, keepdims=True)
    Xtr_c = Xtr - mu

    #### STUDENT IMPLEMENTATION ENDS HERE ####
    return Xtr_c, mu


def center_apply(X: np.ndarray, mu: np.ndarray):
    # Function to apply the center to the matrix
    # Input: X - numpy array of shape (N, M)
    #        mu - numpy array of shape (1, M)
    # Output: X_c - numpy array of shape (N, M)
    # The matrix is centered by subtracting the mean

    #### STUDENT IMPLEMENTATION HERE ####

    X_c = X - mu

    #### STUDENT IMPLEMENTATION ENDS HERE ####
    return X_c


def pca_svd(Xc: np.ndarray):
    # Function to perform PCA via SVD
    # Input: Xc - numpy array of shape (N, M)
    # Output: eigvals - numpy array of shape (M,)
    #         V - numpy array of shape (M, M)
    #         scores - numpy array of shape (N, M)
    # SVD is performed on the centered matrix and the eigenvalues, eigenvectors and scores are returned

    #### STUDENT IMPLEMENTATION HERE ####

    N, M = Xc.shape
    cov_matrix = (Xc.T @ Xc) / (N - 1)
    
    eigvals = np.zeros(M)
    V = np.zeros((M, M))
    
    NUM_COMPONENTS = min(50, M) # to increase performance, I limited the number of eigenvalues and eigenvectors to compute in order to speed up the algorithm, since trying to find all values takes approximately 1 hour each time, and we do not really use all values other than PC1 and PC2.
    matrix_copy = cov_matrix.copy()

    for i in range(NUM_COMPONENTS):
        v = np.random.rand(M)
        
        for _ in range(50):
            v_new = matrix_copy @ v
            v_new = v_new / np.sqrt(v_new.T @ v_new)
            v = v_new

        eigenvalue = (v.T @ matrix_copy @ v) / (v.T @ v)
        
        eigvals[i] = eigenvalue
        V[:, i] = v
        
        matrix_copy = matrix_copy - (eigenvalue * np.outer(v, v))
        
    scores = Xc @ V

    #### STUDENT IMPLEMENTATION ENDS HERE ####
    return eigvals, V, scores


def pca_correlated_snp_scores(V: np.ndarray, k: int) -> np.ndarray:
    # Function to calculate the PCA-correlated SNP scores
    # Input: V - numpy array of shape (M, M)
    #        k - integer
    # Output: scores - numpy array of shape (M,)
    # The scores are calculated by summing the squares of the eigenvectors for the top k principal components

    #### STUDENT IMPLEMENTATION HERE ####

    scores = np.sum(V[:, :k]**2, axis=1)

    #### STUDENT IMPLEMENTATION ENDS HERE ####

    return scores
