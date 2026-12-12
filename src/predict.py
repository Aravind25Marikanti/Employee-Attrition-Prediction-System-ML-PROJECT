import joblib

def load_artifact():
    artifact = joblib.load('employee_attrition_pipeline.joblib')
    return artifact

def preprocess_data(input_data, artifact):

    data = input_data.copy()

    ordinal_encoder = artifact['ordinal_encoder']
    onehot_encoders = artifact['onehot_encoders']
    ordinal_cols = artifact['ordinal_cols']
    nominal_cols = artifact['nominal_cols']
    feature_columns = artifact['feature_columns']

    # Ordinal Encoding
    data[ordinal_cols] = ordinal_encoder.transform(data[ordinal_cols])

    # One-Hot Encoding
    for col in nominal_cols:

        encoder = onehot_encoders[col]

        reshaped_data = data[col].values.reshape(-1, 1)

        encoded_data = encoder.transform(reshaped_data)

        encoded_columns = [
            col + '_' + str(category)
            for category in encoder.categories_[0]
        ]

        data[encoded_columns] = encoded_data.toarray()
        data.drop(col, axis=1, inplace=True)

    # Feature Engineering
    data['Promotions per Year'] = (
        data['Number of Promotions'] / data['Years at Company']
    )

    data['Income per Company Year'] = (
        data['Monthly Income'] / data['Years at Company']
    )

    # Arrange columns in correct order
    data = data[feature_columns]

    return data

def predict_attrition(input_data):

    artifact = load_artifact()

    processed_data = preprocess_data(input_data, artifact)

    model = artifact['model']

    prediction = model.predict(processed_data)

    if prediction[0] == 1:
        return "Left"
    else:
        return "Stayed"

