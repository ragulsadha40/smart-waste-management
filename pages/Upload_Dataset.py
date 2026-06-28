import streamlit as st
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

from sklearn.preprocessing import LabelEncoder, StandardScaler
from sklearn.model_selection import train_test_split

from sklearn.linear_model import LinearRegression, LogisticRegression
from sklearn.neighbors import KNeighborsClassifier
from sklearn.tree import DecisionTreeClassifier, plot_tree
from sklearn.ensemble import RandomForestClassifier
from sklearn.cluster import KMeans
from sklearn.decomposition import PCA

st.set_page_config(
    page_title="Upload Dataset",
    page_icon="📂",
    layout="wide"
)

st.title("📂 Upload Smart Waste Management Dataset")

uploaded_file = st.file_uploader(
    "Upload CSV Dataset",
    type=["csv"]
)

if uploaded_file is not None:

    try:
        df = pd.read_csv(uploaded_file)

        st.success("Dataset Uploaded Successfully")

        st.markdown("---")

        st.subheader("Dataset Preview")

        st.dataframe(df.head(20), use_container_width=True)

        st.markdown("---")

        col1, col2, col3 = st.columns(3)

        with col1:
            st.metric("Rows", df.shape[0])

        with col2:
            st.metric("Columns", df.shape[1])

        with col3:
            st.metric(
                "Missing Values",
                int(df.isnull().sum().sum())
            )

        st.markdown("---")

        st.subheader("Column Names")

        st.write(df.columns.tolist())

        st.markdown("---")

        st.subheader("Missing Values")

        st.dataframe(
            df.isnull().sum(),
            use_container_width=True
        )

        st.markdown("---")

        st.subheader("Statistical Summary")

        st.dataframe(
            df.describe(),
            use_container_width=True
        )

        st.markdown("---")

        st.subheader("Data Preprocessing")

        df = df.copy()

        encoder = LabelEncoder()

        categorical = df.select_dtypes(
            include="object"
        ).columns

        for col in categorical:
            df[col] = encoder.fit_transform(df[col].astype(str))

        st.success("Categorical Columns Encoded Successfully")

        st.markdown("---")

        st.subheader("Correlation Heatmap")

        corr = df.corr(numeric_only=True)

        fig, ax = plt.subplots(figsize=(12, 8))

        image = ax.imshow(
            corr,
            cmap="viridis",
            aspect="auto"
        )

        ax.set_xticks(range(len(corr.columns)))
        ax.set_xticklabels(
            corr.columns,
            rotation=90,
            fontsize=8
        )

        ax.set_yticks(range(len(corr.columns)))
        ax.set_yticklabels(
            corr.columns,
            fontsize=8
        )

        plt.colorbar(image)

        st.pyplot(fig)

        st.markdown("---")

        st.header("Machine Learning Algorithms")

        # ==========================================
        # 1. Linear Regression
        # ==========================================

        st.subheader("📈 Linear Regression")

        X = df[["Population"]]
        y = df["Waste_Generated_KG"]

        X_train, X_test, y_train, y_test = train_test_split(
            X, y,
            test_size=0.2,
            random_state=42
        )

        lr = LinearRegression()
        lr.fit(X_train, y_train)

        accuracy = lr.score(X_test, y_test)

        st.metric("R² Score", f"{accuracy:.3f}")

        prediction = lr.predict(pd.DataFrame({"Population": [5000]}))

        st.success(
            f"Predicted Waste Generated for Population 5000 : {prediction[0]:.2f} KG"
        )

        fig, ax = plt.subplots(figsize=(8, 5))

        ax.scatter(
            X_test,
            y_test,
            color="green",
            alpha=0.6,
            label="Actual"
        )

        ax.plot(
            X_test,
            lr.predict(X_test),
            color="red",
            linewidth=2,
            label="Regression Line"
        )

        ax.set_title("Linear Regression")
        ax.set_xlabel("Population")
        ax.set_ylabel("Waste Generated (KG)")
        ax.legend()

        st.pyplot(fig)

        st.markdown("---")

        # ==========================================
        # 2. Logistic Regression
        # ==========================================

        st.subheader("🚨 Logistic Regression")

        X = df[["Sensor_Level"]]
        y = df["Overflow_Status"]

        X_train, X_test, y_train, y_test = train_test_split(
            X,
            y,
            test_size=0.2,
            random_state=42
        )

        log = LogisticRegression(max_iter=1000)

        log.fit(X_train, y_train)

        accuracy = log.score(X_test, y_test)

        st.metric("Classification Accuracy", f"{accuracy * 100:.2f}%")

        sample = pd.DataFrame({"Sensor_Level": [90]})

        prediction = log.predict(sample)[0]

        if prediction == 1:
            st.error("Prediction : Overflow")
        else:
            st.success("Prediction : No Overflow")

        fig, ax = plt.subplots(figsize=(8, 5))

        ax.scatter(
            df["Sensor_Level"],
            df["Overflow_Status"],
            color="blue",
            alpha=0.5
        )

        ax.set_xlabel("Sensor Level")
        ax.set_ylabel("Overflow Status")
        ax.set_title("Sensor Level vs Overflow Status")

        st.pyplot(fig)

        st.markdown("---")

        # ==========================================
        # 3. K-Nearest Neighbors (KNN)
        # ==========================================

        st.subheader("📍 K-Nearest Neighbors (KNN)")

        X = df[["Population", "Households"]]
        y = df["Zone_Type"]

        X_train, X_test, y_train, y_test = train_test_split(
            X,
            y,
            test_size=0.2,
            random_state=42
        )

        knn = KNeighborsClassifier(n_neighbors=5)

        knn.fit(X_train, y_train)

        accuracy = knn.score(X_test, y_test)

        st.metric("Classification Accuracy", f"{accuracy * 100:.2f}%")

        sample = pd.DataFrame({
            "Population": [5000],
            "Households": [1200]
        })

        prediction = knn.predict(sample)[0]

        st.success(f"Predicted Zone Type : {prediction}")

        fig, ax = plt.subplots(figsize=(8, 5))

        scatter = ax.scatter(
            df["Population"],
            df["Households"],
            c=df["Zone_Type"],
            cmap="viridis",
            alpha=0.7
        )

        ax.set_title("KNN Classification")
        ax.set_xlabel("Population")
        ax.set_ylabel("Households")

        plt.colorbar(scatter)

        st.pyplot(fig)

        st.markdown("---")

        # ==========================================
        # 4. Decision Tree
        # ==========================================

        st.subheader("🌳 Decision Tree")

        X = df[["Population", "Sensor_Level"]]
        y = df["Overflow_Status"]

        X_train, X_test, y_train, y_test = train_test_split(
            X,
            y,
            test_size=0.2,
            random_state=42
        )

        tree = DecisionTreeClassifier(
            random_state=42,
            max_depth=4
        )

        tree.fit(X_train, y_train)

        accuracy = tree.score(X_test, y_test)

        st.metric("Classification Accuracy", f"{accuracy * 100:.2f}%")

        sample = pd.DataFrame({
            "Population": [5000],
            "Sensor_Level": [90]
        })

        prediction = tree.predict(sample)[0]

        if prediction == 1:
            st.error("Prediction : Overflow")
        else:
            st.success("Prediction : No Overflow")

        fig, ax = plt.subplots(figsize=(14, 8))

        plot_tree(
            tree,
            feature_names=["Population", "Sensor_Level"],
            class_names=["No Overflow", "Overflow"],
            filled=True,
            rounded=True,
            fontsize=8
        )

        st.pyplot(fig)

        st.markdown("---")

        # ==========================================
        # 5. Random Forest
        # ==========================================

        st.subheader("🌲 Random Forest")

        X = df[
            [
                "Organic_Waste_KG",
                "Plastic_Waste_KG",
                "Paper_Waste_KG",
                "Metal_Waste_KG",
                "Glass_Waste_KG",
                "E_Waste_KG"
            ]
        ]

        y = df["Waste_Type"]

        X_train, X_test, y_train, y_test = train_test_split(
            X,
            y,
            test_size=0.2,
            random_state=42
        )

        rf = RandomForestClassifier(
            n_estimators=100,
            random_state=42
        )

        rf.fit(X_train, y_train)

        accuracy = rf.score(X_test, y_test)

        st.metric("Classification Accuracy", f"{accuracy * 100:.2f}%")

        sample = pd.DataFrame({
            "Organic_Waste_KG": [20],
            "Plastic_Waste_KG": [12],
            "Paper_Waste_KG": [10],
            "Metal_Waste_KG": [5],
            "Glass_Waste_KG": [4],
            "E_Waste_KG": [2]
        })

        prediction = rf.predict(sample)[0]

        st.success(f"Predicted Waste Type : {prediction}")

        importance = pd.DataFrame({
            "Feature": X.columns,
            "Importance": rf.feature_importances_
        })

        st.subheader("Feature Importance")

        fig, ax = plt.subplots(figsize=(8, 5))

        ax.bar(
            importance["Feature"],
            importance["Importance"],
            color="orange"
        )

        plt.xticks(rotation=45)
        plt.tight_layout()

        st.pyplot(fig)

        st.markdown("---")

        # ==========================================
        # 6. K-Means Clustering
        # ==========================================

        st.subheader("🗺️ K-Means Clustering")

        X = df[
            [
                "Population",
                "Waste_Generated_KG"
            ]
        ]

        kmeans = KMeans(
            n_clusters=3,
            random_state=42,
            n_init=10
        )

        df["Predicted_Cluster"] = kmeans.fit_predict(X)

        st.success("Dataset clustered into 3 groups successfully.")

        fig, ax = plt.subplots(figsize=(8, 6))

        scatter = ax.scatter(
            df["Population"],
            df["Waste_Generated_KG"],
            c=df["Predicted_Cluster"],
            cmap="viridis",
            s=60
        )

        ax.scatter(
            kmeans.cluster_centers_[:, 0],
            kmeans.cluster_centers_[:, 1],
            color="red",
            marker="X",
            s=250,
            label="Centroids"
        )

        ax.set_title("K-Means Clustering")
        ax.set_xlabel("Population")
        ax.set_ylabel("Waste Generated (KG)")
        ax.legend()

        plt.colorbar(scatter)

        st.pyplot(fig)

        st.markdown("---")

        # ==========================================
        # 7. PCA - Sensor Data Reduction
        # ==========================================

        st.subheader("📊 PCA - Sensor Data Reduction")

        sensor_features = df[
            [
                "Sensor_Level",
                "Temperature",
                "Humidity",
                "Bin_Capacity_KG",
                "Waste_Generated_KG",
                "Collection_Efficiency",
                "Route_Distance_KM"
            ]
        ]

        scaler = StandardScaler()
        scaled_features = scaler.fit_transform(sensor_features)

        pca = PCA(n_components=2)

        principal_components = pca.fit_transform(scaled_features)

        pca_df = pd.DataFrame(
            principal_components,
            columns=[
                "Principal Component 1",
                "Principal Component 2"
            ]
        )

        variance = pca.explained_variance_ratio_ * 100

        col1, col2, col3 = st.columns(3)

        with col1:
            st.metric("Original Features", sensor_features.shape[1])

        with col2:
            st.metric("Reduced Features", 2)

        with col3:
            st.metric("Variance Preserved", f"{variance.sum():.2f}%")

        fig, ax = plt.subplots(figsize=(8, 5))

        ax.scatter(
            pca_df["Principal Component 1"],
            pca_df["Principal Component 2"],
            color="purple",
            alpha=0.7
        )

        ax.set_title("PCA - Sensor Data Reduction")
        ax.set_xlabel("Principal Component 1")
        ax.set_ylabel("Principal Component 2")
        ax.grid(True)

        st.pyplot(fig)

        st.markdown("---")

        # ==========================================
        # Waste Type Distribution
        # ==========================================

        st.subheader("🥧 Waste Type Distribution")

        waste_counts = df["Waste_Type"].value_counts()

        fig, ax = plt.subplots(figsize=(6, 6))

        ax.pie(
            waste_counts,
            labels=waste_counts.index,
            autopct="%1.1f%%",
            startangle=90
        )

        ax.axis("equal")

        st.pyplot(fig)

        st.markdown("---")

        # ==========================================
        # Zone-wise Waste Generation
        # ==========================================

        st.subheader("📊 Zone-wise Waste Generation")

        zone_avg = df.groupby("Zone_Type")["Waste_Generated_KG"].mean()

        fig, ax = plt.subplots(figsize=(8, 5))

        ax.bar(
            zone_avg.index.astype(str),
            zone_avg.values,
            color="green"
        )

        ax.set_xlabel("Zone Type")
        ax.set_ylabel("Average Waste Generated (KG)")
        ax.set_title("Average Waste Generation by Zone")

        st.pyplot(fig)

        st.markdown("---")

        # ==========================================
        # Final Prediction Summary
        # ==========================================

        st.subheader("📋 Final Prediction Summary")

        summary = pd.DataFrame({
            "Algorithm": [
                "Linear Regression",
                "Logistic Regression",
                "KNN",
                "Decision Tree",
                "Random Forest",
                "K-Means",
                "PCA"
            ],
            "Purpose": [
                "Predict Waste Generated",
                "Predict Overflow Status",
                "Classify Zone Type",
                "Classify Overflow",
                "Predict Waste Type",
                "Cluster Similar Areas",
                "Reduce Sensor Features"
            ],
            "Status": [
                "Completed",
                "Completed",
                "Completed",
                "Completed",
                "Completed",
                "Completed",
                "Completed"
            ]
        })

        st.dataframe(summary, use_container_width=True)

        st.markdown("---")

        # ==========================================
        # Download Processed Dataset
        # ==========================================

        csv = df.to_csv(index=False).encode("utf-8")

        st.download_button(
            label="📥 Download Processed Dataset",
            data=csv,
            file_name="processed_smart_waste_dataset.csv",
            mime="text/csv"
        )

        st.success("🎉 All 7 Machine Learning Algorithms executed successfully!")

    except Exception as e:
        st.error(f"Error: {e}")

else:
    st.info("📂 Please upload the Smart Waste Management CSV dataset to begin.")
