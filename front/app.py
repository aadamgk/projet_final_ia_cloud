# front/streamlit_app.py
import streamlit as st
import asyncio
from fastmcp import Client
import json
import requests

# ═══════════════════════════════════════════════════════════════════
# CONFIGURATION OLLAMA AWS
# ═══════════════════════════════════════════════════════════════════
OLLAMA_HOST = "http://13.60.233.78:8080"

def ollama_chat(model: str, messages: list, options: dict = None):
    """Fonction pour appeler Ollama via HTTP directement"""
    url = f"{OLLAMA_HOST}/api/chat"
    headers = {
        "Content-Type": "application/json",
        "Accept": "application/json"
    }
    payload = {
        "model": model,
        "messages": messages,
        "stream": False
    }
    if options:
        payload["options"] = options
    
    response = requests.post(url, json=payload, headers=headers, timeout=120)
    response.raise_for_status()
    return response.json()

def ollama_list():
    """Liste les modèles disponibles sur Ollama"""
    url = f"{OLLAMA_HOST}/api/tags"
    response = requests.get(url, timeout=10)
    response.raise_for_status()
    return response.json()

# Configuration de la page (largeur, icône, titre navigateur)
st.set_page_config(
    page_title="California Housing Price Predictor",
    page_icon="🏡",
    layout="wide",
    initial_sidebar_state="expanded"
)

# CSS custom pour un look moderne et premium
st.markdown("""
    <style>
    /* Fond subtil gradient */
    .stApp {
        background: linear-gradient(135deg, #f8fafc 0%, #e2e8f0 100%);
    }
    /* Conteneur principal */
    .main .block-container {
        padding-top: 2rem;
        padding-bottom: 3rem;
        max-width: 1100px;
    }
    /* Titres */
    h1, h2, h3 {
        color: #1e40af !important;
        font-family: 'Segoe UI', system-ui, sans-serif;
    }
    /* Bouton stylé */
    .stButton > button {
        background: linear-gradient(90deg, #3b82f6, #2563eb) !important;
        color: white !important;
        border-radius: 12px !important;
        padding: 0.75rem 2rem !important;
        font-weight: 600 !important;
        border: none !important;
        transition: all 0.3s ease !important;
        width: 100% !important;
    }
    .stButton > button:hover {
        transform: translateY(-2px);
        box-shadow: 0 10px 25px rgba(59,130,246,0.35) !important;
    }
    /* Résultat carte */
    .stSuccess {
        background: #ecfdf5 !important;
        border: 1px solid #6ee7b7 !important;
        border-radius: 12px !important;
        padding: 1.5rem !important;
        margin: 1.5rem 0 !important;
        box-shadow: 0 4px 15px rgba(0,0,0,0.08) !important;
    }
    /* Sidebar améliorée */
    section[data-testid="stSidebar"] {
        background: white !important;
        border-right: 1px solid #e2e8f0 !important;
    }
    </style>
""", unsafe_allow_html=True)

# ────────────────────────────────────────────────
# SIDEBAR – Inputs + image
# ────────────────────────────────────────────────
with st.sidebar:
    st.image(
        "https://images.unsplash.com/photo-1560518883-ce09059eeffa?ixlib=rb-4.0.3&auto=format&fit=crop&w=800&q=80",
        width=280,
        caption="California Dreamin' 🏖️"
    )
    
    st.title("🏡 Configurez la maison")
    st.markdown("Ajustez les paramètres pour estimer le prix médian")

    med_inc    = st.number_input("**MedInc** (revenu médian)", min_value=0.5, max_value=15.0, value=8.32, step=0.1, format="%.2f")
    house_age  = st.number_input("**HouseAge** (âge maison)", min_value=1, max_value=52, value=41, step=1)
    ave_rooms  = st.number_input("**AveRooms** (pièces moyennes)", min_value=1.0, max_value=20.0, value=6.98, step=0.1)
    ave_bedrms = st.number_input("**AveBedrms** (chambres moyennes)", min_value=0.5, max_value=10.0, value=1.02, step=0.1)
    population = st.number_input("**Population** (habitants du bloc)", min_value=10, max_value=5000, value=322, step=10)
    ave_occup  = st.number_input("**AveOccup** (occupation moyenne)", min_value=0.5, max_value=10.0, value=2.55, step=0.1)
    latitude   = st.number_input("**Latitude**", min_value=32.0, max_value=42.0, value=37.88, step=0.01, format="%.2f")
    longitude  = st.number_input("**Longitude**", min_value=-125.0, max_value=-114.0, value=-122.23, step=0.01, format="%.2f")

    st.markdown("---")
    st.caption("Projet IA • Random Forest • MLflow • FastMCP • Heroku • Ollama AWS")

# ────────────────────────────────────────────────
# PAGE PRINCIPALE
# ────────────────────────────────────────────────
st.title("Prédiction Prix Immobilier Californie 🏠")
st.markdown("#### Estimez le prix médian d'une maison en Californie grâce à un modèle entraîné sur le célèbre dataset California Housing (1990)")

st.info("Modifiez les caractéristiques dans la barre latérale puis cliquez sur le bouton ci-dessous.")

# Bouton centré et large
if st.button("Prédire le prix", type="primary", use_container_width=True):
    
    params = {
        "MedInc": med_inc,
        "HouseAge": house_age,
        "AveRooms": ave_rooms,
        "AveBedrms": ave_bedrms,
        "Population": population,
        "AveOccup": ave_occup,
        "Latitude": latitude,
        "Longitude": longitude
    }

    async def call_mcp():
        async with Client("https://mcp-housing-4c6b71fda0e2.herokuapp.com/sse") as client:
            try:
                res = await client.call_tool("predict_price", arguments=params)
                json_str = ""
                if isinstance(res.content, list):
                    for item in res.content:
                        if hasattr(item, 'text'):
                            json_str += item.text
                else:
                    json_str = str(res.content)
                return json.loads(json_str)
            except Exception as e:
                return {"error": str(e)}

    with st.spinner("Calcul en cours..."):
        result = asyncio.run(call_mcp())

    if "error" in result:
        st.error(f"Erreur : {result['error']}")
    else:
        # Affichage résultat dans une belle carte
        st.success(f"**Prix médian estimé : {result['predicted_price']:,} {result['unit']}**")
        
        col_left, col_right = st.columns([1, 2])
        with col_left:
            st.metric(
                label="Prix prédit",
                value=f"{result['predicted_price']:,} $",
                delta=None,
                delta_color="normal"
            )
        with col_right:
            st.markdown("**Caractéristiques envoyées :**")
            st.json(result["features_received"])

        st.caption("Prédiction réalisée via Random Forest servi par MLflow et FastMCP")

        # ────────────────────────────────────────────────
        # EXPLICATION AUTOMATIQUE PAR OLLAMA (AWS)
        # ────────────────────────────────────────────────
        st.markdown("### Explication par l'IA (Ollama sur AWS)")

        prix = result['predicted_price']
        unit = result['unit']
        features = json.dumps(result["features_received"], indent=2, ensure_ascii=False)

        prompt_explication = f"""
Tu es un expert immobilier en Californie. Parle en français naturel et rassurant.
Explique en 4-6 phrases pourquoi cette maison est estimée à {prix:,} {unit}.
Sois positif, mentionne les points forts et faibles sans être trop négatif.
Caractéristiques :
{features}
"""

        with st.spinner("Génération de l'explication par Ollama (AWS)..."):
            try:
                # Vérifie si Ollama est disponible
                ollama_list()  # Test rapide
                
                rep = ollama_chat(
                    model='gpt-oss:120b-cloud',
                    messages=[{'role': 'user', 'content': prompt_explication}],
                    options={'temperature': 0.7}
                )
                explication = rep['message']['content']
                st.info(explication)
            except Exception as e:
                st.warning(f"Ollama AWS semble inaccessible : {str(e)}")
                st.info(f"Vérifiez que le serveur AWS ({OLLAMA_HOST}) est bien démarré et accessible.")
                try:
                    models = ollama_list().get('models', [])
                    st.info("Modèles disponibles : " + ", ".join([m['name'] for m in models]))
                except:
                    st.error("Impossible de se connecter au serveur Ollama AWS.")

        # ────────────────────────────────────────────────
        # CHAT INTERACTIF SUR LA PREDICTION
        # ────────────────────────────────────────────────
        st.markdown("### Pose une question sur cette prédiction")

        if "ollama_chat" not in st.session_state:
            st.session_state.ollama_chat = []

        # Garder seulement les 10 derniers messages
        if len(st.session_state.ollama_chat) > 10:
            st.session_state.ollama_chat = st.session_state.ollama_chat[-10:]

        # Afficher historique
        for msg in st.session_state.ollama_chat:
            with st.chat_message(msg["role"]):
                st.markdown(msg["content"])

        # Input utilisateur
        if question := st.chat_input("Votre question (ex: Pourquoi ce prix ? Comment augmenter la valeur ?)"):
            st.session_state.ollama_chat.append({"role": "user", "content": question})
            with st.chat_message("user"):
                st.markdown(question)

            # Contexte + historique récent
            contexte = f"Prix estimé : {prix:,} {unit}\nCaractéristiques : {features}"
            hist_recent = "\n".join([f"{m['role']}: {m['content']}" for m in st.session_state.ollama_chat[-4:]])
            full_prompt = f"{contexte}\nHistorique récent :\n{hist_recent}\nQuestion : {question}\nRéponds en français, de façon experte et concise."

            with st.spinner("Réponse en cours..."):
                try:
                    rep = ollama_chat(
                        model='gpt-oss:120b-cloud',
                        messages=[{'role': 'user', 'content': full_prompt}],
                        options={'temperature': 0.7}
                    )
                    reponse = rep['message']['content']
                    st.session_state.ollama_chat.append({"role": "assistant", "content": reponse})
                    with st.chat_message("assistant"):
                        st.markdown(reponse)
                except Exception as e:
                    st.error(f"Erreur Ollama : {str(e)}")

# Footer
st.markdown("---")
st.caption("Application développée avec Streamlit • FastMCP • MLflow • Ollama AWS • Déployée sur GCP Cloud Run • Février 2026")