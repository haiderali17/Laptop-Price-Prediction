import streamlit as st
import pandas as pd
import joblib
from pathlib import Path

# ---------------------------------
# Page Configuration
# ---------------------------------

st.set_page_config(
    page_title="Laptop Price Prediction",
    page_icon="💻",
    layout="wide"
)

# ---------------------------------
# Load Model
# ---------------------------------

BASE_DIR = Path(__file__).resolve().parent

MODEL_PATH = BASE_DIR / "model.pkl"

model = joblib.load(MODEL_PATH)

# ---------------------------------
# Header
# ---------------------------------

st.title("💻 Laptop Price Prediction")

st.caption(
    "Predict laptop prices based on hardware specifications using Machine Learning."
)

st.divider()

# ---------------------------------
# Sidebar
# ---------------------------------

st.sidebar.title("📋 About")

st.sidebar.success("✅ Best Regression Model")

st.sidebar.markdown("""
### Project Details

- 💻 Dataset: Laptop Price Dataset
- 🤖 Machine Learning Regression
- 🐍 Python
- 🎈 Streamlit
""")

st.sidebar.divider()

st.sidebar.info(
    "Enter laptop specifications and click **Predict Price**."
)

# ---------------------------------
# Laptop Specifications
# ---------------------------------

st.subheader("📝 Laptop Specifications")

col1, col2 = st.columns(2)

st.subheader("📝 Laptop Specifications")

col1, col2 = st.columns(2)


# ---------------------------------
# Left Column
# ---------------------------------

with col1:

    company = st.selectbox(
        "Company",
        [
            "Acer",
            "Apple",
            "Asus",
            "Chuwi",
            "Dell",
            "Fujitsu",
            "Google",
            "HP",
            "Huawei",
            "LG",
            "Lenovo",
            "MSI",
            "Mediacom",
            "Microsoft",
            "Razer",
            "Samsung",
            "Toshiba",
            "Vero",
            "Xiaomi"
        ]
    )

    product = st.text_input(
        "Product Name",
        "Inspiron"
    )

    type_name = st.selectbox(
        "Laptop Type",
        [
            "Notebook",
            "Gaming",
            "Ultrabook",
            "2 in 1 Convertible",
            "Workstation",
            "Netbook"
        ]
    )

    inches = st.slider(
        "Screen Size (Inches)",
        10.0,
        18.0,
        15.6
    )

    screen_resolution = st.selectbox(
        "Screen Resolution",
        [
            "1920x1080",
            "1366x768",
            "1600x900",
            "2560x1440",
            "2560x1600",
            "3840x2160"
        ]
    )

    cpu = st.selectbox(
        "Processor",
        [
            "Intel Core i3",
            "Intel Core i5",
            "Intel Core i7",
            "Intel Celeron",
            "Intel Pentium",
            "AMD Ryzen 3",
            "AMD Ryzen 5",
            "AMD Ryzen 7"
        ]
    )

    # ---------------------------------
# Right Column
# ---------------------------------

with col2:

    ram = st.selectbox(
        "RAM (GB)",
        [2, 4, 8, 16, 32, 64]
    )

    memory = st.selectbox(
        "Storage",
        [
            "128GB SSD",
            "256GB SSD",
            "512GB SSD",
            "1TB HDD",
            "256GB SSD + 1TB HDD",
            "512GB SSD + 1TB HDD"
        ]
    )

    gpu = st.selectbox(
        "Graphics Card",
        [
            "Intel HD Graphics",
            "Intel UHD Graphics",
            "Nvidia GTX 1050",
            "Nvidia GTX 1650",
            "Nvidia RTX 3050",
            "AMD Radeon"
        ]
    )

    os = st.selectbox(
        "Operating System",
        [
            "Windows 10",
            "Windows 11",
            "Mac OS",
            "Linux",
            "No OS"
        ]
    )

    weight = st.number_input(
        "Weight (kg)",
        min_value=0.5,
        max_value=5.0,
        value=2.0
    )

    # ---------------------------------
# Predict Button
# ---------------------------------

col1, col2, col3 = st.columns([2,1,2])

with col2:

    predict = st.button(
        "💰 Predict Price",
        type="primary"
    )

if predict:

    # -------- Feature Engineering --------

    cpu_brand = cpu.split()[0]
    gpu_brand = gpu.split()[0]

    touchscreen = 0
    ips = 0

    x_res = int(screen_resolution.split("x")[0])
    y_res = int(screen_resolution.split("x")[1])

    ppi = (((x_res ** 2) + (y_res ** 2)) ** 0.5) / inches

    ssd = 1 if "SSD" in memory else 0
    hdd = 1 if "HDD" in memory else 0

    # -------- Create Input DataFrame --------

    input_df = pd.DataFrame({

        "Company": [company],
        "Product": [product],
        "TypeName": [type_name],
        "Inches": [inches],
        "Ram": [ram],
        "OpSys": [os],
        "Weight": [weight],
        "Cpu Brand": [cpu_brand],
        "Touchscreen": [touchscreen],
        "IPS": [ips],
        "X_res": [x_res],
        "Y_res": [y_res],
        "PPI": [ppi],
        "HDD": [hdd],
        "SSD": [ssd],
        "GPU Brand": [gpu_brand]

    })

    prediction = model.predict(input_df)[0]

    st.divider()

    st.subheader("💻 Estimated Laptop Price")

    st.success(f"€ {prediction:,.2f}")

    st.metric(
        label="Estimated Price",
        value=f"€ {prediction:,.2f}"
    )

    st.info(
        "The predicted value represents the estimated market price of the laptop based on the selected specifications."
    )

# ---------------------------------
# Footer
# ---------------------------------

st.divider()

st.caption(
    "Built by Haider Ali | Laptop Price Prediction | Streamlit + Scikit-learn"
)



    