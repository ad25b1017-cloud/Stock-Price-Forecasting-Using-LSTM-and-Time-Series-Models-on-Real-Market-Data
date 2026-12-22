import numpy as np
from sklearn.preprocessing import MinMaxScaler
from tensorflow.keras import Sequential
from tensorflow.keras.layers import GRU, Dense, Dropout
from tensorflow.keras.callbacks import EarlyStopping

def _sequences(values, lookback):
    X, y = [], []
    for i in range(lookback, len(values)):
        X.append(values[i-lookback:i, 0]); y.append(values[i, 0])
    return np.asarray(X).reshape(-1,lookback,1), np.asarray(y)

def fit_predict(series, test_size, horizon, lookback=30, epochs=25):
    values = series.values.reshape(-1,1).astype(float)
    split = len(values)-test_size
    scaler = MinMaxScaler().fit(values[:split])
    scaled = scaler.transform(values)
    X,y = _sequences(scaled,lookback)
    ntrain = max(1,split-lookback)
    model = Sequential([GRU(48, input_shape=(lookback,1), return_sequences=True),
                        Dropout(0.2), GRU(24), Dropout(0.2), Dense(1)])
    model.compile(optimizer="adam",loss="mse")
    model.fit(X[:ntrain],y[:ntrain],epochs=epochs,batch_size=32,validation_split=0.1,
              callbacks=[EarlyStopping(patience=5,restore_best_weights=True)],verbose=0)
    pred = scaler.inverse_transform(model.predict(X[ntrain:],verbose=0).reshape(-1,1)).ravel()
    actual = series.iloc[split:]
    model.fit(X,y,epochs=max(8,epochs//2),batch_size=32,verbose=0)
    window=scaled[-lookback:].copy(); future=[]
    for _ in range(horizon):
        p=model.predict(window.reshape(1,lookback,1),verbose=0)[0,0]
        future.append(p); window=np.vstack([window[1:],[[p]]])
    future=scaler.inverse_transform(np.asarray(future).reshape(-1,1)).ravel()
    return actual,pred,future,model
