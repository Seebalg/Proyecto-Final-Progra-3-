import joblib
import pandas as pd
import numpy as np
from sklearn.ensemble import RandomForestClassifier


class ModelPredictor:
    def __init__(self, model_path):
        """
        Inicializa el predictor cargando el modelo entrenado
        """
        try:
            self.model = joblib.load(model_path)
            self.is_loaded = True
            print("✅ Modelo ML cargado exitosamente")
        except Exception as e:
            self.is_loaded = False
            print(f"❌ Error cargando el modelo: {e}")

    def predict(self, input_data):
        """
        Realiza predicciones con nuevos datos
        """
        if not self.is_loaded:
            return "Modelo no cargado"

        # Convertir a DataFrame
        if isinstance(input_data, dict):
            input_df = pd.DataFrame([input_data])
        else:
            input_df = pd.DataFrame(input_data)

        # Asegurar el orden de las columnas
        expected_columns = ['ph', 'humidity', 'temperature', 'N', 'P', 'K']
        input_df = input_df[expected_columns]

        # Hacer predicción
        try:
            prediction = self.model.predict(input_df)
            probabilities = self.model.predict_proba(input_df)

            # Mapear categorías
            categories = {0: 'Bajo', 1: 'Medio', 2: 'Alto', 3: 'Muy Alto'}
            predicted_category = categories.get(prediction[0], 'Desconocido')

            return {
                'categoria': predicted_category,
                'probabilidades': dict(zip(['Bajo', 'Medio', 'Alto', 'Muy Alto'], probabilities[0])),
                'confianza': float(np.max(probabilities[0]))
            }
        except Exception as e:
            return f"Error en predicción: {e}"

    def get_model_info(self):
        """
        Obtiene información del modelo
        """
        if not self.is_loaded:
            return "Modelo no cargado"

        return {
            'tipo': type(self.model).__name__,
            'caracteristicas': getattr(self.model, 'n_features_in_', 'Desconocido'),
            'clases': getattr(self.model, 'classes_', 'Desconocido')
        }