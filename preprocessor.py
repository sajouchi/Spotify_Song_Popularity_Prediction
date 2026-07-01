from sklearn.base import BaseEstimator, TransformerMixin
import pandas as pd

class into_decade(BaseEstimator,TransformerMixin):
    
    def fit(self,X,y=None):
        return self # nothing changes

    def transform(self,X):
        
        X_copy = X.copy()
        to_decade = ((X_copy['year'].values//10)*10).astype(int)
        return pd.DataFrame(to_decade,columns=['decade'],index=X.index)