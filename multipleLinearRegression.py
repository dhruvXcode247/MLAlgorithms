class MultipleLinearRegression {
    def __init__(self):
        self.coeff_=None
        self.intercept_=None
    
    def fit(self,X_train,y_train):
        X_train=np.insert(X_train,0,1,axis=1)

        # calculate coefficients using the Normal Equation
        betas=np.linalg.inv(np.dot(X_train.T,X_train)).dot(X_train.T).dot(y_train)
        
        self.intercept_=betas[0]
        self.coeff_=betas[1:]

    def predict(self,X_test):
        y_pred=np.dot(X_test,self.coeff_)+self.intercept_
        return y_pred
}