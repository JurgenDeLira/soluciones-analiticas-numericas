

## Archivos
- `main.py` — ejecuta Euler y compara con la solución exacta.
- `tabla_resultados.csv` — t, y_euler, y_exacta, error_abs.
- `comparacion.png` — gráfica comparativa.
- `requirements.txt` — dependencias.

## Cómo ejecutar
```bash
python -m venv .venv
# Activar: Windows -> .venv\Scripts\activate   |  macOS/Linux -> source .venv/bin/activate
pip install -r requirements.txt
python main.py
