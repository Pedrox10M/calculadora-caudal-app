import math
import streamlit as st


def calculate_flow(diameter_cm: float, velocity_m_s: float) -> float:
    """Calcular el caudal Q en m3/s.

    Parámetros:
    - diameter_cm: diámetro en centímetros
    - velocity_m_s: velocidad en m/s

    Retorna:
    - caudal en m3/s
    """
    if diameter_cm < 0 or velocity_m_s < 0:
        raise ValueError("Los valores no pueden ser negativos")
    # convertir diámetro a metros
    d_m = diameter_cm / 100.0
    area = math.pi * (d_m / 2) ** 2
    return area * velocity_m_s


def main():
    st.set_page_config(page_title="Calculadora de Caudal para Tuberías", layout="centered")
    st.title("Calculadora de Caudal para Tuberías")

    # Mostrar fórmula
    st.latex(r"Q = A \cdot v")

    # Inputs en dos columnas
    col1, col2 = st.columns(2)
    with col1:
        diameter = st.number_input(
            "Diámetro de la tubería (cm)", min_value=0.0, value=10.0, step=0.1, format="%.3f"
        )
    with col2:
        velocity = st.number_input(
            "Velocidad del fluido (m/s)", min_value=0.0, value=1.0, step=0.1, format="%.3f"
        )

    # Botón de cálculo
    if st.button("Calcular Caudal"):
        try:
            q = calculate_flow(diameter, velocity)
            # Mostrar resultado destacado
            st.markdown("---")
            st.markdown(f"### Resultado")
            st.markdown(f"<div style='background:#F0F9FF;padding:12px;border-radius:8px'><h2 style='color:#0066CC;margin:0'> {q:.6f} m³/s</h2></div>", unsafe_allow_html=True)
            # Información adicional
            st.write(f"Área de la sección transversal: {math.pi*(diameter/100/2)**2:.6f} m²")
        except Exception as e:
            st.error(f"Error: {e}")


if __name__ == "__main__":
    main()
