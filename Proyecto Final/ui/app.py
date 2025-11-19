import tkinter as tk
from tkinter import ttk, messagebox
import sys
import os

# Agregar el directorio model_ml al path
sys.path.append(os.path.join(os.path.dirname(__file__), '..'))

from model_ml.predictor import ModelPredictor


class FarmingApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Smart Farming Predictor")
        self.root.geometry("500x450")

        # Cargar modelo con ruta corregida
        model_path = os.path.join(os.path.dirname(__file__), '..', 'model_ml', 'mejor_modelo_entrenado.joblib')
        self.predictor = ModelPredictor(model_path)

        self.create_widgets()

    def create_widgets(self):
        # Título
        title_label = ttk.Label(self.root, text="Predicción de Lluvia para Agricultura",
                                font=('Arial', 14, 'bold'))
        title_label.pack(pady=10)

        # Frame de entrada
        input_frame = ttk.Frame(self.root)
        input_frame.pack(pady=20, padx=20, fill='x')

        # Campos de entrada
        self.entries = {}
        fields = [
            ('ph', 'pH del suelo (0-14):'),
            ('humidity', 'Humedad (%):'),
            ('temperature', 'Temperatura (°C):'),
            ('N', 'Nitrógeno (N):'),
            ('P', 'Fósforo (P):'),
            ('K', 'Potasio (K):')
        ]

        for field, label in fields:
            row = ttk.Frame(input_frame)
            row.pack(fill='x', pady=5)

            ttk.Label(row, text=label, width=25).pack(side='left')
            entry = ttk.Entry(row)
            entry.pack(side='left', fill='x', expand=True)
            self.entries[field] = entry

        # Botón de predicción
        predict_btn = ttk.Button(self.root, text="Predecir Lluvia", command=self.predict)
        predict_btn.pack(pady=10)

        # Frame de resultados
        self.result_frame = ttk.LabelFrame(self.root, text="Resultado de la Predicción")
        self.result_frame.pack(pady=10, padx=20, fill='x')

        self.result_label = ttk.Label(self.result_frame, text="Ingresa los datos y haz clic en Predecir",
                                      font=('Arial', 10), justify='left')
        self.result_label.pack(pady=10)

    def predict(self):
        try:
            # Obtener datos de entrada
            input_data = {}
            for field, entry in self.entries.items():
                value = entry.get()
                if not value:
                    messagebox.showerror("Error", f"Por favor ingresa un valor para {field}")
                    return
                input_data[field] = float(value)

            # Hacer predicción
            result = self.predictor.predict(input_data)

            if isinstance(result, dict):
                # Mostrar resultados
                result_text = f"📊 RESULTADO DE LA PREDICCIÓN:\n\n"
                result_text += f"🌧️  Categoría de Lluvia: {result['categoria']}\n"
                result_text += f"🎯 Confianza: {result['confianza']:.2%}\n\n"
                result_text += f"📈 Probabilidades:\n"
                result_text += f"   • Bajo: {result['probabilidades']['Bajo']:.2%}\n"
                result_text += f"   • Medio: {result['probabilidades']['Medio']:.2%}\n"
                result_text += f"   • Alto: {result['probabilidades']['Alto']:.2%}\n"
                result_text += f"   • Muy Alto: {result['probabilidades']['Muy Alto']:.2%}"

                self.result_label.config(text=result_text)
            else:
                messagebox.showerror("Error", result)

        except ValueError:
            messagebox.showerror("Error", "Por favor ingresa valores numéricos válidos")
        except Exception as e:
            messagebox.showerror("Error", f"Error inesperado: {e}")


def main():
    root = tk.Tk()
    app = FarmingApp(root)
    root.mainloop()


if __name__ == "__main__":
    main()