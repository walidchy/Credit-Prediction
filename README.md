# Credit Prediction API

Credit Prediction API is a Flask-based backend service that uses a trained machine learning model (`credit_model.pkl`) to predict whether a client can repay a loan.  

## Project Overview
This API provides predictive insights for financial institutions and businesses to assess credit risk. It analyzes client data, including personal, financial, and household information, and calculates the probability of repayment.  

The service is designed to be fast, reliable, and easily integrated into web or mobile applications. It can serve multiple client requests concurrently, providing real-time predictions and feature references.

## Key Features
- **Loan Repayment Prediction**: Uses a machine learning pipeline to determine if a client is likely to repay a loan.
- **Probability Output**: Provides a confidence score for each prediction.
- **Feature Reference**: Offers a list of required features for predictions to ensure proper data input.
- **Scalable**: Can handle multiple requests at once for large-scale applications.
- **Integration-ready**: Designed to connect with frontends or third-party applications via REST API.

## Endpoints
1. **`/`**  
   - Health check endpoint to verify that the API is running.  
2. **`/predict`** (POST)  
   - Accepts client data in JSON format and returns the predicted repayment outcome and probability.  
3. **`/features`** (GET)  
   - Returns the list of expected input features for the prediction model.

## Use Cases
- Credit scoring for banks and microfinance institutions.
- Risk assessment for lending platforms.
- Integration in financial apps to provide real-time loan eligibility insights.
- Support for decision-making in credit approval processes.

## Model
- Based on a pre-trained machine learning pipeline (`credit_model.pkl`).
- Handles numerical and categorical data for accurate predictions.
- Produces interpretable outputs for practical use in financial decisions.

Credit Prediction API enables businesses to make data-driven lending decisions efficiently, minimizing financial risk and improving client evaluation.
