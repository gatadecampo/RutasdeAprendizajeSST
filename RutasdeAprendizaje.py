import json
import math
import re
import unicodedata
import pandas as pd
import streamlit as st
import streamlit.components.v1 as components

# =============================================================================
# 0. BRANDING BUK 2026 — MODO OSCURO AZUL DE ALTO CONTRASTE (UX/UI)
# =============================================================================
def aplicar_branding_buk_dark():
    st.markdown("""
    <style>
    @import url('https://fonts.googleapis.com/css2?family=Urbanist:wght@400;500;600;700&display=swap');

    html, body, .stApp {
        font-family: 'Urbanist', sans-serif !important;
        color: #FDF2E7;
    }

    .stApp, [data-testid="stAppViewContainer"] {
        background:
            radial-gradient(circle at 88% 8%, rgba(0, 89, 255, 0.30) 0%, rgba(4, 4, 127, 0) 45%),
            radial-gradient(circle at 10% 90%, rgba(113, 214, 255, 0.14) 0%, rgba(4, 4, 127, 0) 40%),
            #04047F !important;
    }

    [data-testid="stHeader"] { background: transparent !important; }

    .block-container {
        padding-top: 2rem !important;
        padding-bottom: 4rem !important;
        max-width: 1220px !important;
    }

    h1, h2, h3, h4, h5, h6 {
        font-family: 'Urbanist', sans-serif !important;
        color: #FDF2E7 !important;
        font-weight: 700 !important;
        letter-spacing: -0.02em !important;
    }

    [data-testid="stWidgetLabel"] p,
    [data-testid="stMarkdownContainer"] > p,
    [data-testid="stCheckbox"] label span,
    [data-testid="stCheckbox"] p {
        color: #FDF2E7 !important;
        font-family: 'Urbanist', sans-serif !important;
        font-weight: 600 !important;
        font-size: 0.98rem !important;
    }

    [data-testid="stCaptionContainer"] p {
        color: rgba(253, 242, 231, 0.85) !important;
        font-size: 0.92rem !important;
    }

    .buk-hero {
        background: linear-gradient(135deg, rgba(0, 89, 255, 0.32) 0%, rgba(255, 255, 255, 0.07) 100%);
        border: 1.5px solid rgba(113, 214, 255, 0.42);
        border-radius: 20px;
        padding: 1.75rem 2rem;
        margin-bottom: 1.5rem;
        backdrop-filter: blur(14px);
    }
    .buk-badge {
        display: inline-block;
        background: #0059FF;
        color: #FDF2E7 !important;
        font-weight: 700;
        font-size: 1.3rem;
        letter-spacing: -0.03em;
        padding: 0.28rem 0.95rem;
        border-radius: 12px;
        margin-bottom: 0.6rem;
    }
    .buk-step-tag {
        display: inline-block;
        color: #71D6FF !important;
        font-size: 0.82rem;
        font-weight: 700;
        text-transform: uppercase;
        letter-spacing: 0.08em;
        margin-bottom: 0.35rem;
    }

    [data-testid="stVerticalBlockBorderWrapper"] {
        background: rgba(0, 89, 255, 0.13) !important;
        border: 1.5px solid rgba(113, 214, 255, 0.40) !important;
        border-radius: 18px !important;
        padding: 1.4rem 1.55rem !important;
        box-shadow: 0 12px 32px rgba(2, 2, 65, 0.40);
        margin-bottom: 1.25rem !important;
    }

    /* Inputs, TextAreas, Selectboxes y Multiselect en Blanco + Texto Dark Blue (#04047F) */
    div[data-baseweb="input"],
    div[data-baseweb="base-input"],
    div[data-baseweb="textarea"] {
        background-color: #FFFFFF !important;
        border-radius: 12px !important;
    }
    div[data-baseweb="input"],
    div[data-baseweb="textarea"] {
        border: 2px solid #71D6FF !important;
    }
    div[data-baseweb="input"] input,
    div[data-baseweb="textarea"] textarea,
    input[type="text"],
    textarea {
        background-color: #FFFFFF !important;
        color: #04047F !important;
        -webkit-text-fill-color: #04047F !important;
        caret-color: #0059FF !important;
        font-family: 'Urbanist', sans-serif !important;
        font-weight: 600 !important;
        font-size: 0.98rem !important;
    }
    input::placeholder,
    textarea::placeholder {
        color: rgba(4, 4, 127, 0.50) !important;
        -webkit-text-fill-color: rgba(4, 4, 127, 0.50) !important;
        opacity: 1 !important;
        font-weight: 400 !important;
    }

    div[data-baseweb="select"] > div {
        background-color: #FFFFFF !important;
        border: 2px solid #71D6FF !important;
        border-radius: 12px !important;
        color: #04047F !important;
    }
    div[data-baseweb="select"] * {
        color: #04047F !important;
        -webkit-text-fill-color: #04047F !important;
        font-family: 'Urbanist', sans-serif !important;
        font-weight: 600 !important;
    }
    span[data-baseweb="tag"] {
        background-color: #0059FF !important;
        border-radius: 8px !important;
    }
    span[data-baseweb="tag"] *,
    span[data-baseweb="tag"] span {
        color: #FFFFFF !important;
        -webkit-text-fill-color: #FFFFFF !important;
    }
    span[data-baseweb="tag"] svg { fill: #FFFFFF !important; }
    div[data-baseweb="select"] svg { fill: #04047F !important; color: #04047F !important; }

    div[data-baseweb="input"]:focus-within,
    div[data-baseweb="textarea"]:focus-within,
    div[data-baseweb="select"] > div:focus-within {
        border-color: #0059FF !important;
        box-shadow: 0 0 0 3px rgba(113, 214, 255, 0.40) !important;
    }

    div[data-baseweb="popover"],
    div[data-baseweb="popover"] > div,
    div[data-baseweb="menu"],
    ul[role="listbox"] {
        background-color: #FFFFFF !important;
        border: 2px solid #0059FF !important;
        border-radius: 12px !important;
    }
    li[role="option"],
    li[role="option"] span,
    li[role="option"] div,
    div[data-baseweb="menu"] li {
        background-color: #FFFFFF !important;
        color: #04047F !important;
        -webkit-text-fill-color: #04047F !important;
        font-family: 'Urbanist', sans-serif !important;
        font-weight: 600 !important;
    }
    li[role="option"]:hover,
    li[role="option"]:hover span,
    li[role="option"]:hover div,
    li[role="option"][aria-selected="true"],
    li[role="option"][aria-selected="true"] span,
    li[role="option"][aria-selected="true"] div {
        background-color: #0059FF !important;
        color: #FFFFFF !important;
        -webkit-text-fill-color: #FFFFFF !important;
    }

    /* File Uploader */
    [data-testid="stFileUploaderDropzone"] {
        background-color: #FDF2E7 !important;
        border: 2px dashed #0059FF !important;
        border-radius: 14px !important;
        padding: 1.25rem !important;
    }
    [data-testid="stFileUploaderDropzone"] div,
    [data-testid="stFileUploaderDropzone"] span,
    [data-testid="stFileUploaderDropzone"] small,
    [data-testid="stFileUploaderDropzone"] p,
    [data-testid="stFileUploaderFile"],
    [data-testid="stFileUploaderFile"] div,
    [data-testid="stFileUploaderFile"] span,
    [data-testid="stFileUploaderFile"] small {
        color: #04047F !important;
        -webkit-text-fill-color: #04047F !important;
        font-weight: 600 !important;
    }
    [data-testid="stFileUploaderFile"] {
        background-color: #FFFFFF !important;
        border: 1.5px solid #0059FF !important;
        border-radius: 10px !important;
        padding: 0.45rem 0.85rem !important;
    }
    [data-testid="stFileUploaderDropzone"] [data-testid="stBaseButton-secondary"],
    [data-testid="stFileUploaderDropzone"] button[kind="secondary"] {
        background-color: #0059FF !important;
        color: #FFFFFF !important;
        border: none !important;
        border-radius: 10px !important;
        font-weight: 700 !important;
    }
    [data-testid="stFileUploaderDropzone"] [data-testid="stBaseButton-secondary"] *,
    [data-testid="stFileUploaderDropzone"] button[kind="secondary"] * {
        color: #FFFFFF !important;
        -webkit-text-fill-color: #FFFFFF !important;
    }

    /* Botones */
    div.stButton > button {
        background-color: #0059FF !important;
        color: #FFFFFF !important;
        border: 1.5px solid #71D6FF !important;
        border-radius: 12px !important;
        padding: 0.7rem 1.4rem !important;
        font-weight: 700 !important;
        font-size: 1.02rem !important;
        box-shadow: 0 6px 20px rgba(0, 89, 255, 0.45) !important;
        transition: all 0.2s ease !important;
    }
    div.stButton > button p, div.stButton > button span {
        color: #FFFFFF !important;
        -webkit-text-fill-color: #FFFFFF !important;
        font-weight: 700 !important;
    }
    div.stButton > button:hover {
        background-color: #71D6FF !important;
        border-color: #FDF2E7 !important;
        transform: translateY(-1px);
    }
    div.stButton > button:hover p, div.stButton > button:hover span {
        color: #04047F !important;
        -webkit-text-fill-color: #04047F !important;
    }

    div.stDownloadButton > button {
        background-color: #FDF2E7 !important;
        color: #04047F !important;
        border: 2px solid #71D6FF !important;
        border-radius: 12px !important;
        padding: 0.75rem 1.5rem !important;
        font-weight: 700 !important;
        font-size: 1.02rem !important;
        box-shadow: 0 6px 20px rgba(0, 0, 0, 0.30) !important;
        transition: all 0.2s ease !important;
    }
    div.stDownloadButton > button p, div.stDownloadButton > button span {
        color: #04047F !important;
        -webkit-text-fill-color: #04047F !important;
        font-weight: 700 !important;
    }
    div.stDownloadButton > button:hover {
        background-color: #71D6FF !important;
        transform: translateY(-1px);
    }

    /* Expanders, Sliders, Métricas, Alertas y Tablas */
    [data-testid="stExpander"],
    [data-testid="stExpander"] details,
    [data-testid="stExpander"] summary,
    [data-testid="stExpanderDetails"] {
        background-color: #060D6E !important;
        color: #FDF2E7 !important;
    }
    [data-testid="stExpander"] {
        border: 1.5px solid rgba(113, 214, 255, 0.38) !important;
        border-radius: 14px !important;
        overflow: hidden !important;
    }
    [data-testid="stExpander"] summary p,
    [data-testid="stExpander"] summary span,
    [data-testid="stExpander"] summary svg {
        color: #FDF2E7 !important;
        fill: #71D6FF !important;
        font-weight: 600 !important;
    }
    [data-testid="stSlider"] p, [data-testid="stSlider"] span,
    [data-testid="stTickBarMin"], [data-testid="stTickBarMax"], [data-testid="stThumbValue"] {
        color: #FDF2E7 !important;
    }

    [data-testid="stMetric"] {
        background: #071070 !important;
        border: 1.5px solid rgba(113, 214, 255, 0.42) !important;
        border-radius: 14px !important;
        padding: 1rem 1.25rem !important;
    }
    [data-testid="stMetricLabel"] p {
        color: #71D6FF !important;
        font-weight: 700 !important;
        font-size: 0.92rem !important;
    }
    [data-testid="stMetricValue"] div {
        color: #FDF2E7 !important;
        font-weight: 700 !important;
    }

    [data-testid="stAlert"] {
        background-color: #08127A !important;
        border: 1.5px solid rgba(113, 214, 255, 0.48) !important;
        border-left: 6px solid #71D6FF !important;
        border-radius: 12px !important;
        color: #FDF2E7 !important;
    }
    [data-testid="stAlert"] p, [data-testid="stAlert"] span {
        color: #FDF2E7 !important;
    }

    [data-testid="stDataFrame"] {
        border: 2px solid rgba(113, 214, 255, 0.45) !important;
        border-radius: 14px !important;
        overflow: hidden !important;
    }
    hr { border-color: rgba(113, 214, 255, 0.25) !important; }
    </style>
    """, unsafe_allow_html=True)


def render_boton_copiar_gemini(texto_a_copiar):
    """Botón HTML/JS con estilo Buk que copia el paquete completo al portapapeles."""
    payload_json = json.dumps(texto_a_copiar)
    components.html(
        f"""
        <style>
        @import url('https://fonts.googleapis.com/css2?family=Urbanist:wght@600;700&display=swap');
        body {{ margin: 0; padding: 0; background: transparent; font-family: 'Urbanist', sans-serif; }}
        .buk-copy-btn {{
            width: 100%;
            background-color: #0059FF;
            color: #FFFFFF;
            border: 1.5px solid #71D6FF;
            border-radius: 12px;
            padding: 0.78rem 1.4rem;
            font-family: 'Urbanist', sans-serif;
            font-weight: 700;
            font-size: 1.02rem;
            cursor: pointer;
            box-shadow: 0 6px 18px rgba(0, 89, 255, 0.38);
            transition: all 0.2s ease;
            display: flex;
            align-items: center;
            justify-content: center;
            gap: 0.5rem;
        }}
        .buk-copy-btn:hover {{
            background-color: #71D6FF;
            color: #04047F;
            border-color: #FDF2E7;
        }}
        .buk-copy-btn.copied {{
            background-color: #FDF2E7;
            color: #04047F;
            border-color: #71D6FF;
        }}
        </style>
        <button id="copyBtn" class="buk-copy-btn" onclick="copiarDatos()">
            📋 Copiar datos para asesor fichas SST Gemini
        </button>
        <script>
        const texto = {payload_json};
        async function copiarDatos() {{
            const btn = document.getElementById('copyBtn');
            try {{
                await navigator.clipboard.writeText(texto);
            }} catch (err) {{
                const ta = document.createElement('textarea');
                ta.value = texto;
                ta.style.position = 'fixed';
                ta.style.opacity = '0';
                document.body.appendChild(ta);
                ta.focus();
                ta.select();
                document.execCommand('copy');
                document.body.removeChild(ta);
            }}
            btn.classList.add('copied');
            btn.innerHTML = '✅ ¡Datos copiados! Pégalos en tu asesor fichas SST Gemini';
            setTimeout(() => {{
                btn.classList.remove('copied');
                btn.innerHTML = '📋 Copiar datos para asesor fichas SST Gemini';
            }}, 3200);
        }}
        </script>
        """,
        height=62,
    )


# =============================================================================
# 0. CONFIGURACIÓN DEL MOTOR
# =============================================================================
CAMPOS_PESO = {
    "Nombre": 3.0,
    "Descripción": 2.0,
    "Normativa": 1.0,
    "Subcategoría": 0.5,
    "Público objetivo": 0.5,
}

FUERZA_FRASE_EXACTA = 1.00
FUERZA_TODAS_LAS_PALABRAS = 0.85
FUERZA_PARCIAL = 0.40
COBERTURA_MIN_PARCIAL = 0.60

UMBRAL_DEFECTO = 2.5
PUNTAJE_MIN_UNA_FRASE = 1.7

PAISES_SOPORTADOS = ["Chile", "México", "Colombia", "Perú"]

OPCIONES_ESTATUS_IA = [
    "Proponer con IA",
    "Obligatorio",
    "Obligatorio condicionado",
    "Sugerido",
]

NORMAS = {
    "Decreto 44": {
        "tipo": "norma",
        "campos": {"Normativa": r"\bn\s*44\b"},
    },
    "Salud mental y Riesgo Psicosocial": {
        "tipo": "norma",
        "campos": {
            "Normativa": r"psicosocial|salud mental|karin|21\s?643|istas",
            "Subcategoría": r"psicosocial|salud mental",
        },
    },
    "Protocolos del MINSAL (Ministerio de Salud)": {
        "tipo": "norma",
        "campos": {"Normativa": r"protocolo"},
    },
    "Ley 16.744": {
        "tipo": "norma",
        "campos": {"Normativa": r"16\s?744"},
    },
    "Decreto 594": {
        "tipo": "norma",
        "campos": {"Normativa": r"\bn\s*594\b"},
    },
    "Perfil: supervisores": {
        "tipo": "perfil",
        "campos": {"Público objetivo": r"supervisor|capataz|jefatura|linea de mando"},
    },
    "Perfil: prevencionistas": {
        "tipo": "perfil",
        "campos": {"Público objetivo": r"prevencionista|encargad[oa]s? de (la )?prevencion"},
    },
    "Perfil: Comités Paritarios de Higiene y Seguridad o CPHS": {
        "tipo": "perfil",
        "campos": {"Público objetivo": r"cphs|comites? paritari|comites? de higiene"},
    },
    "Perfil: empleadores": {
        "tipo": "perfil",
        "campos": {"Público objetivo": r"empleador|directivo|gerenc|gerente|alta direccion"},
    },
    "Industria: Construcción": {
        "tipo": "industria",
        "campos": {"Industria": r"construcc", "Público objetivo": r"construcc"},
    },
    "Industria: Minería": {
        "tipo": "industria",
        "campos": {"Industria": r"miner", "Público objetivo": r"miner"},
    },
    "Industria: Inmobiliaria": {
        "tipo": "industria",
        "campos": {"Industria": r"inmobiliari", "Público objetivo": r"inmobiliari"},
    },
    "Industria: Agrícola": {
        "tipo": "industria",
        "campos": {"Industria": r"agricol", "Público objetivo": r"agricol|agro"},
    },
    "Industria: Manufacturera": {
        "tipo": "industria",
        "campos": {"Industria": r"manufactur", "Público objetivo": r"manufactur"},
    },
    "Industria: Logística": {
        "tipo": "industria",
        "campos": {"Industria": r"logistic", "Público objetivo": r"logistic"},
    },
    "Industria: Salud": {
        "tipo": "industria",
        "campos": {
            "Industria": r"\bsalud\b",
            "Público objetivo": r"personal de (la )?salud(?! ocupacional)|\btens\b|cuidadores|pacientes|enfermer|clinic|hospital",
        },
    },
}

BONUS_NORMA = 0.75
PUNTAJE_PERFIL = 3.0

# =============================================================================
# 1. LIMPIEZA, TRANSFORMACIÓN Y DETECCIÓN DE PAÍS DESDE DATOS
# =============================================================================
def normalizar_texto(texto):
    if texto is None or (not isinstance(texto, str) and pd.isna(texto)):
        return ""
    texto = str(texto).lower().replace("\\n", " ")
    texto = "".join(c for c in unicodedata.normalize("NFD", texto) if unicodedata.category(c) != "Mn")
    texto = re.sub(r"[^a-z0-9\s]", " ", texto)
    return re.sub(r"\s+", " ", texto).strip()


def raiz(palabra):
    if len(palabra) > 3:
        if palabra.endswith("es") and palabra[-3] in "nlrdzsj":
            palabra = palabra[:-2]
        elif palabra.endswith("s"):
            palabra = palabra[:-1]
    return palabra[:6]


def _a_minutos(horas, minutos, pedagogica=False):
    return int(round(horas * (45 if pedagogica else 60) + minutos))


def extraer_minutos(texto):
    if texto is None or (not isinstance(texto, str) and pd.isna(texto)):
        return 0
    t = str(texto).lower().replace(",", ".").strip()
    if re.fullmatch(r"\d+(\.\d+)?", t):
        return int(float(t))
    h = re.search(r"(\d+(?:\.\d+)?)\s*(?:horas?|hrs?|h)\b", t)
    m = re.search(r"(\d+)\s*(?:minutos?|mins?|min)\b", t)
    return _a_minutos(float(h.group(1)) if h else 0, int(m.group(1)) if m else 0)


def extraer_minutos_exigidos(texto):
    if not texto or not str(texto).strip():
        return None
    t = str(texto).lower().replace(",", ".")
    pedag = "pedag" in t
    h = re.search(r"(\d+(?:\.\d+)?)\s*(?:horas?|hrs?|h)\b", t)
    m = re.search(r"(\d+)\s*(?:minutos?|mins?|min)\b", t)
    if not h and not m:
        return None
    return _a_minutos(float(h.group(1)) if h else 0, int(m.group(1)) if m else 0, pedag)


def formatear_duracion(minutos_totales):
    minutos_totales = int(minutos_totales)
    if minutos_totales <= 0:
        return "0 min"
    horas, minutos = divmod(minutos_totales, 60)
    if horas > 0:
        return f"{horas} h {minutos} min" if minutos > 0 else f"{horas} hora(s)"
    return f"{minutos} min"


def limpiar_columnas(df):
    df.columns = [str(c).strip() for c in df.columns]

    def aplanar(valor):
        if pd.isna(valor):
            return ""
        lineas = re.split(r"\r\n|\r|\n|\\n", str(valor))
        return "; ".join(l.strip() for l in lineas if l.strip())

    for col in df.columns:
        if df[col].dtype == "object":
            df[col] = df[col].apply(aplanar)
    return df


def detectar_paises_datos(df_seleccion, df_catalogo, nombre_archivo=""):
    """
    Infiere el país o países directamente de los datos proporcionados (sin país fijo por defecto).
    Orden de prioridad:
      1. Columna 'País'/'Pais' en los cursos seleccionados (y luego en el catálogo).
      2. Patrones legales en la columna 'Normativa' de los cursos seleccionados (y luego catálogo).
      3. Nombre del archivo cargado.
    """
    patrones_columna_pais = {
        "Chile": r"\b(chile|chl|cl)\b",
        "México": r"\b(mexico|mex|mx)\b",
        "Colombia": r"\b(colombia|col|co)\b",
        "Perú": r"\b(peru|per|pe)\b",
    }
    patrones_normativa = {
        "Chile": r"\b(16\s?744|minsal|suseso|21\s?643|karin|prexor|planesi|tmert)\b|\bd\s?s\s*(n\s*)?(44|594|40|54)\b",
        "México": r"\b(nom\s+\d+|stps|imss|ley federal del trabajo)\b",
        "Colombia": r"\b(1072|0?312|copasst|arl|1562|2404|2764)\b",
        "Perú": r"\b(29783|sunafil|essalud|005\s+2012\s+tr)\b",
    }

    # 1. Buscar en columna País
    col_pais = next(
        (c for c in df_catalogo.columns if normalizar_texto(c) in ("pais", "paises", "country")),
        None,
    )
    if col_pais:
        for etiqueta_origen, df_fuente in (
            (f"columna «{col_pais}» de los cursos seleccionados", df_seleccion),
            (f"columna «{col_pais}» del catálogo", df_catalogo),
        ):
            if df_fuente is not None and not df_fuente.empty and col_pais in df_fuente.columns:
                texto_paises = " ".join(normalizar_texto(v) for v in df_fuente[col_pais].dropna().unique())
                encontrados = [p for p, pat in patrones_columna_pais.items() if re.search(pat, texto_paises)]
                if encontrados:
                    return encontrados, etiqueta_origen

    # 2. Buscar en columna Normativa
    if "Normativa" in df_catalogo.columns:
        for etiqueta_origen, df_fuente in (
            ("columna «Normativa» de los cursos seleccionados", df_seleccion),
            ("columna «Normativa» del catálogo", df_catalogo),
        ):
            if df_fuente is not None and not df_fuente.empty and "Normativa" in df_fuente.columns:
                texto_norm = " ".join(normalizar_texto(v) for v in df_fuente["Normativa"].dropna().unique())
                encontrados = [p for p, pat in patrones_normativa.items() if re.search(pat, texto_norm)]
                if encontrados:
                    return encontrados, etiqueta_origen

    # 3. Buscar en el nombre del archivo subido
    if nombre_archivo:
        base_archivo = re.sub(r"\.(csv|xlsx|xls)$", "", str(nombre_archivo), flags=re.IGNORECASE)
        norm_archivo = normalizar_texto(base_archivo)
        encontrados = [p for p, pat in patrones_columna_pais.items() if re.search(pat, norm_archivo)]
        if encontrados:
            return encontrados, f"nombre del archivo («{nombre_archivo}»)"

    return [], ""


# =============================================================================
# 2. VOCABULARIO: STOPWORDS Y SINÓNIMOS
# =============================================================================
STOPWORDS = {
    "el","la","los","las","un","una","unos","unas","de","del","al","y","e","o","u","para","por","con","sin","sobre","entre","hacia","hasta","segun","tras","que","como","uso","frente","ante","donde",
    "manejo","operacion","manipulacion","realizar","aplicar","identificar","reconocer","comprender","entender","prevenir","evitar","conocer","proteger","mantener","asegurar","garantizar","promover","desarrollar","fomentar","implementar","utilizar",
    "procedimiento","procedimientos","prevencion","medida","medidas","sistema","sistemas","seguro","seguridad","riesgo","riesgos","salud","trabajo","empresa","empresas","programa","plan","norma","ley","decreto","capacitacion","curso","evaluacion","control","controles","identificacion","analisis","gestion","aplicacion","accion","acciones","condicion","condiciones","entorno","laboral","lesion","lesiones","accidente","accidentes","dano","danos","incidente","incidentes","trabajador","trabajadores","colaborador","colaboradores","empleador","empleadores","cumplimiento","legal","vigente","exigencia","requisito","requisitos","conocimiento","conocimientos","general","generales","especifico","especificos","tecnico","tecnicos",
    "suseso","dt","seremi","sgsst","iper","ist","achs","mutual","isl","minsal","protocolo","enfermedad","enfermedades","profesional","profesionales","higiene","industrial","matriz","ocupacional",
    "elemento","elementos","personal","equipo","equipos","individual","inspeccion","inspeccionar","mantenimiento","mantencion","cuidado","recambio","instruccion","teorico","practica","practico","basico","basica",
    "marco","normativo","competencias","descripcion","speaker","nombre","duracion",
}

GRUPOS_SINONIMOS = [
    "auditivo auditiva oido oidos audicion hipoacusia ruido prexor sordera orejera orejeras tapon tapones",
    "ocular oculares ojo ojos vision vista visual lente lentes antiparra antiparras gafas anteojos",
    "respiratorio respiratoria respirador respiradores mascarilla mascarillas polvo aerosol gas gases vapor vapores",
    "silice planesi silicosis neumoconiosis polvo",
    "mano manos guante guantes dedo dedos",
    "pie pies calzado zapato zapatos bota botas botin",
    "cabeza casco cascos craneo",
    "altura arnes caida caidas",
    "mmc carga cargas levantamiento sobreesfuerzo",
    "tmert musculoesqueletico musculoesqueleticos ergonomia ergonomico postura postural biomecanico lumbalgia",
    "psicosocial psicosociales estres burnout acoso",
    "mental psicologico psicologica emocional",
    "evacuacion simulacro siniestro",
    "fuego incendio incendios extintor extintores combustion",
    "auxilio auxilios rcp reanimacion desmayo lipotimia",
    "conduccion conducir conductor conductores vehiculo vehiculos chofer defensivo",
    "radiacion ultravioleta uv solar fotoproteccion",
    "alcohol droga drogas",
    "comite comites cphs paritario paritarios",
    "atrapamiento atrapar aplastamiento cizallamiento movil moviles",
    "corte cortes cortante cortantes laceracion amputacion",
    "hipobaria hipoxia altitud soroche",
    "pausa pausas descanso micropausa estiramiento",
    "herramienta herramientas maquina maquinas",
    "epp epi proteccion",
]

def _construir_sinonimos(grupos):
    mapa = {}
    for g in grupos:
        raices = {raiz(w) for w in normalizar_texto(g).split()}
        for r in raices:
            mapa.setdefault(r, set()).update(raices)
    return mapa

SINONIMOS = _construir_sinonimos(GRUPOS_SINONIMOS)

# =============================================================================
# 3. MOTOR DE SCORING Y EMPAQUETADOR PARA ASESOR GEMINI
# =============================================================================
def indexar_catalogo(df):
    cursos = []
    for _, row in df.iterrows():
        campos, todo = {}, set()
        for campo in CAMPOS_PESO:
            if campo in df.columns:
                lista = [raiz(w) for w in normalizar_texto(row.get(campo, "")).split()]
                campos[campo] = (lista, set(lista))
                todo |= set(lista)
        cursos.append({"campos": campos, "todo": todo})
    return cursos


def preparar_frase(frase, cursos):
    norm = normalizar_texto(frase)
    palabras = norm.split()
    if not palabras:
        return None
    significativas = [w for w in palabras if w not in STOPWORDS and len(w) >= 2]
    if len(palabras) == 1 and not significativas:
        return None

    alternativas = []
    for w in significativas:
        r = raiz(w)
        alternativas.append({r} | SINONIMOS.get(r, set()))

    n = len(cursos)
    idfs = []
    for alt in alternativas:
        df_ = sum(1 for c in cursos if alt & c["todo"])
        idfs.append(math.log((n + 1) / (df_ + 1)) + 1)

    return {
        "original": frase.strip(),
        "raices": [raiz(w) for w in palabras],
        "alternativas": alternativas,
        "idf": idfs,
    }


def _contiene_secuencia(lista, sub):
    n = len(sub)
    return n > 0 and any(lista[i:i + n] == sub for i in range(len(lista) - n + 1))


def fuerza_match(fp, lista, conjunto):
    if _contiene_secuencia(lista, fp["raices"]):
        return FUERZA_FRASE_EXACTA
    if not fp["alternativas"]:
        return 0.0
    presentes = [bool(alt & conjunto) for alt in fp["alternativas"]]
    if all(presentes):
        return FUERZA_TODAS_LAS_PALABRAS
    if len(fp["alternativas"]) >= 2:
        cobertura = sum(i for i, p in zip(fp["idf"], presentes) if p) / sum(fp["idf"])
        if cobertura >= COBERTURA_MIN_PARCIAL:
            return FUERZA_PARCIAL * cobertura
    return 0.0


def puntuar_curso(curso, frases_prep):
    total, mejor_frase, detalle = 0.0, 0.0, []
    for fp in frases_prep:
        mejor, campo_mejor = 0.0, ""
        for campo, (lista, conjunto) in curso["campos"].items():
            peso = CAMPOS_PESO[campo]
            if peso * FUERZA_FRASE_EXACTA <= mejor:
                continue
            p = peso * fuerza_match(fp, lista, conjunto)
            if p > mejor:
                mejor, campo_mejor = p, campo
        if mejor > 0:
            total += mejor
            mejor_frase = max(mejor_frase, mejor)
            detalle.append((mejor, f"{fp['original']} ({campo_mejor})"))
    detalle.sort(key=lambda x: -x[0])
    return total, mejor_frase, "; ".join(d for _, d in detalle)


def separar_palabras_clave(texto):
    texto = re.sub(r"(?i)^\s*palabras\s+clave(\s+para\s+programa)?\s*:?\s*", "", texto.strip())
    frases = [f.strip(" .\t\"'•-") for f in re.split(r"[,;\n]+", texto)]
    return [f for f in frases if f]


def evaluar_norma(df, cfg):
    resultado = []
    for _, row in df.iterrows():
        aciertos = [
            campo for campo, patron in cfg["campos"].items()
            if campo in df.columns and re.search(patron, normalizar_texto(row[campo]))
        ]
        resultado.append(aciertos)
    return resultado


def es_perfil_o_industria(nombre):
    cfg = NORMAS.get(nombre)
    return bool(cfg) and cfg["tipo"] in ("perfil", "industria")


def calcular_ranking(df, frases, tema, norma, umbral, exigir_norma, modo="union"):
    cursos = indexar_catalogo(df)
    consultas = list(frases)
    if tema and tema.strip():
        consultas.append(tema.strip())
    frases_prep = [fp for fp in (preparar_frase(f, cursos) for f in consultas) if fp]

    res = [puntuar_curso(c, frases_prep) for c in cursos]
    out = df.copy()
    out["Score"] = [round(r[0], 2) for r in res]
    out["_mejor_frase"] = [r[1] for r in res]
    out["Coincidencias"] = [r[2] for r in res]

    cfg = NORMAS.get(norma)
    tipo = cfg["tipo"] if cfg else None
    aciertos = evaluar_norma(out, cfg) if cfg else [[] for _ in range(len(out))]
    out["Cita la norma"] = [bool(a) for a in aciertos]
    cita = out["Cita la norma"]

    entra_kw = (out["Score"] >= umbral) & (out["_mejor_frase"] >= PUNTAJE_MIN_UNA_FRASE)
    bonus = pd.Series(0.0, index=out.index)

    if tipo in ("perfil", "industria"):
        if not frases_prep:
            entra = cita
        elif modo == "interseccion":
            entra = entra_kw & cita
        else:
            entra = entra_kw | cita
        bonus[cita] = PUNTAJE_PERFIL
        out["Coincidencias"] = [
            (f"{norma} [{', '.join(a)}]" + (f"; {k}" if k else "")) if a else k
            for a, k in zip(aciertos, out["Coincidencias"])
        ]
    elif tipo == "norma":
        entra = (entra_kw & cita) if exigir_norma else entra_kw
        bonus[cita & (out["Score"] > 0)] = BONUS_NORMA
    else:
        entra = entra_kw

    out["_entra"] = entra
    out["Score"] = out["Score"] + bonus
    return out.sort_values("Score", ascending=False).reset_index(drop=True)


def evaluar_cumplimiento(total_min, exigida_txt, solo_oal):
    exigidos = extraer_minutos_exigidos(exigida_txt)
    if exigidos is None:
        texto = "Duración exigida no cuantificable: validar manualmente"
    elif total_min >= exigidos:
        texto = f"Cumple duración exigida (+{formatear_duracion(total_min - exigidos)})"
    else:
        texto = f"No cumple: faltan {formatear_duracion(exigidos - total_min)}"
    if solo_oal:
        texto += " | Exige OAL: los cursos Bukplay son complementarios"
    return texto


def sugerir_publico_por_defecto(norma_str, df_sel):
    perfiles_sugeridos = {
        "Perfil: supervisores": "Supervisores, jefaturas, capataces y línea de mando",
        "Perfil: prevencionistas": "Prevencionistas de riesgos y encargados de SST",
        "Perfil: Comités Paritarios de Higiene y Seguridad o CPHS": "Integrantes titulares y suplentes del Comité o instancia paritaria de SST",
        "Perfil: empleadores": "Empleadores, alta dirección, gerencias y directivos",
    }
    if norma_str in perfiles_sugeridos:
        return perfiles_sugeridos[norma_str]
    if "Público objetivo" in df_sel.columns:
        valores = [v.strip() for v in df_sel["Público objetivo"].dropna().unique() if str(v).strip()]
        if valores:
            return "; ".join(valores[:3])[:180]
    return "Colaboradores y roles expuestos al riesgo según sus funciones"


def construir_payload_asesor_gemini(
    paises,
    nombre_ruta,
    publico_ruta,
    norma_base,
    exigencia_duracion,
    solo_oal,
    df_cursos,
    duraciones_fmt,
    estatus_map,
):
    """Empaqueta los 5 insumos requeridos por el asesor de fichas SST en Gemini."""
    paises_str = ", ".join(paises)
    todos_definidos = all(e != "Proponer con IA" for e in estatus_map.values()) and len(estatus_map) > 0

    lineas = [
        "DATOS DE LA RUTA PARA COMPLETAR FICHA SST",
        "=========================================",
        f"1. País o países de la ruta: {paises_str}",
        f"2. Nombre de la ruta: {nombre_ruta}",
        f"3. Público de la ruta (roles): {publico_ruta}",
        f"   - Marco / referencia seleccionada: {norma_base}",
    ]
    if exigencia_duracion and exigencia_duracion != "No especificada":
        lineas.append(f"   - Exigencia de duración referencial: {exigencia_duracion}")
    if solo_oal:
        lineas.append(
            "   - Matiz legal importante: esta formación exige ser impartida por un organismo administrador/aseguradora "
            "autorizada; los cursos de Bukplay operan como refuerzo o complemento preventivo."
        )

    lineas.append("")
    if todos_definidos:
        lineas.append("4. Lista de cursos de la ruta (con estatus definido; ajusta el orden según secuencia pedagógica):")
    else:
        lineas.append(
            "4. Lista de cursos de la ruta (propón el estatus de los marcados como «Por definir» con una línea de "
            "justificación y el orden pedagógico antes de redactar la tabla final):"
        )

    col_cuando = next(
        (c for c in df_cursos.columns if normalizar_texto(c).startswith("cuando")),
        None,
    )
    col_pais = next(
        (c for c in df_cursos.columns if normalizar_texto(c) in ("pais", "paises", "country")),
        None,
    )

    for idx, (_, row) in enumerate(df_cursos.iterrows(), start=1):
        nombre_c = str(row.get("Nombre", "")).strip()
        est_c = estatus_map.get(nombre_c, "Proponer con IA")
        est_txt = "Por definir (proponer)" if est_c == "Proponer con IA" else est_c
        dur_c = duraciones_fmt.loc[row.name] if row.name in duraciones_fmt.index else str(row.get("Duración", ""))
        desc_c = str(row.get("Descripción", "")).strip()
        norm_c = str(row.get("Normativa", "")).strip()
        comp_c = str(row.get("Competencias", "")).strip()
        pub_c = str(row.get("Público objetivo", "")).strip()
        pais_c = str(row.get(col_pais, "")).strip() if col_pais else ""
        cuando_c = str(row.get(col_cuando, "")).strip() if col_cuando else ""

        etiqueta_pais_curso = pais_c if (pais_c and normalizar_texto(pais_c) != "todos") else paises_str

        lineas.append(f"\n   Curso {idx}: «{nombre_c}»")
        lineas.append(f"   - Estatus: {est_txt}")
        lineas.append(f"   - Duración: {dur_c}")
        if pais_c:
            lineas.append(f"   - País en catálogo: {pais_c}")
        if desc_c:
            lineas.append(f"   - Descripción: {desc_c}")
        if comp_c:
            lineas.append(f"   - Competencias: {comp_c}")
        if pub_c:
            lineas.append(f"   - Público sugerido en catálogo: {pub_c}")
        if norm_c:
            lineas.append(f"   - Normativa aplicable ({etiqueta_pais_curso}): {norm_c}")
        else:
            lineas.append(
                f"   - Normativa aplicable ({etiqueta_pais_curso}): sin norma específica en los datos "
                "(verificar con el área legal o de SST local)"
            )
        if cuando_c:
            lineas.append(f"   - Referencia catálogo («Cuándo realizarlo» / notas): {cuando_c}")

    lineas.append(
        f"\n5. Nota sobre normativa: utiliza exclusivamente la normativa aplicable a {paises_str} proporcionada "
        "en los cursos anteriores (no asumas ni traslades normativa de otro país sin fuente)."
    )
    return "\n".join(lineas)


def leer_catalogo(archivo):
    if archivo.name.lower().endswith(".csv"):
        for enc in ("utf-8-sig", "latin-1"):
            try:
                archivo.seek(0)
                return pd.read_csv(archivo, encoding=enc)
            except UnicodeDecodeError:
                continue
    return pd.read_excel(archivo)


# =============================================================================
# 4. INTERFAZ STREAMLIT (UX/UI OPTIMIZADA + CONECTOR GEMINI)
# =============================================================================
st.set_page_config(
    page_title="Generador de Rutas SST CHILE | Bukplay",
    page_icon="📘",
    layout="wide",
)

aplicar_branding_buk_dark()

st.markdown("""
<div class="buk-hero">
    <div>
        <div class="buk-badge">buk</div>
        <h1 style="margin: 0; font-size: 2.1rem; line-height: 1.05;">Generador de Rutas de Aprendizaje SST</h1>
        <p style="margin: 0.45rem 0 0 0; color: #FDF2E7; opacity: 0.90; font-size: 1.02rem;">
            Motor de scoring semántico con sinónimos SST · Bukplay
        </p>
    </div>
</div>
""", unsafe_allow_html=True)

# PASO 1: Carga de Catálogo
with st.container(border=True):
    st.markdown('<div class="buk-step-tag">Paso 01 · Base de Datos</div>', unsafe_allow_html=True)
    archivo_subido = st.file_uploader(
        "Sube el catálogo consolidado de SST (CSV o Excel)",
        type=["csv", "xlsx", "xls"],
    )

if archivo_subido is not None:
    try:
        df_catalogo = limpiar_columnas(leer_catalogo(archivo_subido))
        paises_cat, fuente_cat = detectar_paises_datos(None, df_catalogo, archivo_subido.name)
        info_pais_txt = f" · País detectado: **{', '.join(paises_cat)}** ({fuente_cat})" if paises_cat else ""
        st.success(
            f"📄 Documento activo: **{archivo_subido.name}** — **{len(df_catalogo)} cursos** listos para cruzar{info_pais_txt}."
        )

        faltantes = [c for c in ("Nombre", "Descripción") if c not in df_catalogo.columns]
        if faltantes:
            st.error(f"Al catálogo le faltan columnas obligatorias: {', '.join(faltantes)}")
            st.stop()

        # PASO 2: Parámetros de Configuración
        with st.container(border=True):
            st.markdown('<div class="buk-step-tag">Paso 02 · Configuración Normativa y Semántica</div>', unsafe_allow_html=True)

            col_norma, col_tema, col_horas = st.columns([1.1, 1.4, 1.1])
            with col_norma:
                opciones = list(NORMAS.keys()) + ["Otra (Manual)"]
                seleccion_norma = st.selectbox("Norma / Perfil / Industria:", opciones)
                nombre_norma = (
                    st.text_input("Escribe el nombre de la Norma:")
                    if seleccion_norma == "Otra (Manual)" else seleccion_norma
                )
            perfil_ind = es_perfil_o_industria(seleccion_norma)

            with col_tema:
                nombre_tema = st.text_input("Tema / Módulo:", placeholder="Ej: Uso y Mantención de EPP")
            with col_horas:
                duracion_exigida = st.text_input(
                    "Duración Exigida por Norma:", placeholder="Ej: 1 hora cronológica, 8 horas..."
                )
                exclusividad = st.selectbox(
                    "Quién puede impartirlo:",
                    ["Interno / terceros", "Exclusivo OAL / Entidad autorizada"],
                )

            if perfil_ind:
                st.info(
                    "👤 **Modo Perfil / Industria activo:** el sistema cruza directamente contra las columnas "
                    "*Público objetivo* e *Industria*. Las palabras clave son **opcionales**."
                )

            palabras_clave_input = st.text_area(
                "Palabras clave de NotebookLM (opcional en perfil / industria):" if perfil_ind
                else "Pega las 'PALABRAS CLAVE PARA PROGRAMA' de NotebookLM:",
                placeholder="Ej: cascos, calzado de seguridad, protección auditiva, guantes...",
                height=95,
            )

            exigir_norma = False
            modo_combinar = "union"
            with st.expander("⚙️ Ajustes avanzados de precisión"):
                umbral = st.slider(
                    "Puntaje mínimo para entrar a la ruta (palabras clave)", 0.5, 6.0, UMBRAL_DEFECTO, 0.25,
                    help="Más bajo = más cursos (mayor amplitud). Más alto = solo coincidencias estrictas.",
                )
                if perfil_ind:
                    modo_txt = st.selectbox(
                        "Si ingresas palabras clave junto con un perfil / industria:",
                        [
                            "Perfil/industria O palabras clave (unión)",
                            "Perfil/industria Y palabras clave (intersección)",
                        ],
                    )
                    modo_combinar = "interseccion" if "intersección" in modo_txt else "union"
                else:
                    exigir_norma = st.checkbox(
                        "Mostrar solo cursos cuya columna 'Normativa' cite la norma seleccionada", value=False
                    )

            st.markdown("<div style='height: 0.4rem;'></div>", unsafe_allow_html=True)
            generar_click = st.button("🚀 Generar Ruta de Aprendizaje", use_container_width=True)

        if generar_click:
            frases = separar_palabras_clave(palabras_clave_input)
            if not frases and not perfil_ind:
                st.session_state.pop("resultado", None)
                st.session_state.pop("df_editor_input", None)
                st.warning("⚠️ Debes ingresar al menos una palabra clave para evaluar esta norma.")
            else:
                ranking = calcular_ranking(
                    df_catalogo, frases, nombre_tema, nombre_norma, umbral, exigir_norma, modo_combinar
                )

                col_dur_rank = next((c for c in ranking.columns if c.lower().startswith("duraci")), None)
                dur_col_val = ranking[col_dur_rank] if col_dur_rank else ""

                df_editor_input = pd.DataFrame({
                    "Incluir": ranking["_entra"],
                    "Estatus ficha": ["Proponer con IA"] * len(ranking),
                    "Score": ranking["Score"],
                    "Nombre": ranking.get("Nombre", ""),
                    "Duración": dur_col_val,
                    "Normativa": ranking.get("Normativa", ""),
                    "Coincidencias": ranking["Coincidencias"],
                })

                df_preseleccion = ranking[ranking["_entra"]]
                paises_det, fuente_det = detectar_paises_datos(df_preseleccion, df_catalogo, archivo_subido.name)

                norma_clean = nombre_norma or "Norma General"
                tema_clean = nombre_tema or ""
                titulo_sugerido = f"{norma_clean} - {tema_clean}".strip(" -") if tema_clean else norma_clean

                st.session_state["df_editor_input"] = df_editor_input
                st.session_state["paises_ficha_multiselect"] = paises_det
                st.session_state["nombre_ficha_input"] = titulo_sugerido
                st.session_state["publico_ficha_input"] = sugerir_publico_por_defecto(norma_clean, df_preseleccion)
                st.session_state["resultado"] = {
                    "ranking": ranking,
                    "norma": norma_clean,
                    "tema": tema_clean or "Tema General",
                    "exigida": duracion_exigida or "No especificada",
                    "oal": exclusividad.startswith("Exclusivo"),
                    "fuente_pais": fuente_det,
                }

        # --- PASOS 3, 4 y 5: Curaduría, CSV y Conector Asesor Gemini ---
        if "resultado" in st.session_state and "df_editor_input" in st.session_state:
            res = st.session_state["resultado"]
            ranking = res["ranking"]

            with st.container(border=True):
                st.markdown('<div class="buk-step-tag">Paso 03 · Curaduría Experta</div>', unsafe_allow_html=True)
                st.subheader("🛠️ Selección y Ajuste de Cursos")
                st.caption(
                    "Marca o desmarca casillas en 'Incluir' para ajustar la ruta. "
                    "Opcionalmente, define el 'Estatus ficha' o déjalo en 'Proponer con IA' para que Gemini lo sugiera:"
                )

                edited_df = st.data_editor(
                    st.session_state["df_editor_input"],
                    column_config={
                        "Incluir": st.column_config.CheckboxColumn("✅ Incluir", help="Incluir curso en la ruta final"),
                        "Estatus ficha": st.column_config.SelectboxColumn(
                            "Estatus ficha",
                            options=OPCIONES_ESTATUS_IA,
                            required=True,
                            help="Estatus para el asesor de fichas SST Gemini",
                        ),
                        "Score": st.column_config.NumberColumn("Score", format="%.2f"),
                    },
                    disabled=["Score", "Nombre", "Duración", "Normativa", "Coincidencias"],
                    use_container_width=True,
                    hide_index=True,
                    key="editor_interactivo_rutas",
                )

            filas_incluidas = edited_df[edited_df["Incluir"]]
            indices_seleccionados = filas_incluidas.index
            df_filtrado = ranking.loc[indices_seleccionados].copy()

            estatus_por_curso = dict(zip(filas_incluidas["Nombre"], filas_incluidas["Estatus ficha"]))

            if "Nombre" in df_filtrado.columns:
                df_filtrado = df_filtrado.drop_duplicates(subset=["Nombre"])

            if df_filtrado.empty:
                st.warning("⚠️ No hay ningún curso seleccionado. Marca al menos una casilla en la tabla superior.")
            else:
                col_dur = next((c for c in df_filtrado.columns if c.lower().startswith("duraci")), None)
                dur_num = (
                    df_filtrado[col_dur].apply(extraer_minutos)
                    if col_dur else pd.Series([0] * len(df_filtrado), index=df_filtrado.index)
                )
                dur_fmt_series = dur_num.apply(formatear_duracion)
                total_minutos = int(dur_num.sum())

                # PASO 4: TABLA FINAL COMERCIAL (6 COLUMNAS ESTRICTAS)
                df_tabla = pd.DataFrame({
                    "Nombre del curso": df_filtrado.get("Nombre", ""),
                    "Speaker": df_filtrado.get("Speaker", ""),
                    "Descripción": df_filtrado.get("Descripción", ""),
                    "Duración": dur_fmt_series,
                    "Marco normativo": df_filtrado.get("Normativa", ""),
                    "Competencias": df_filtrado.get("Competencias", ""),
                }).reset_index(drop=True)

                estado = evaluar_cumplimiento(total_minutos, res["exigida"], res["oal"])
                fila_vacia = pd.DataFrame([[None] * 6], columns=df_tabla.columns)
                fila_resumen = pd.DataFrame([[
                    f"RUTA: {res['norma']} - {res['tema']}",
                    f"EXIGENCIA: {res['exigida']}",
                    f"Cursos Bukplay: {len(df_tabla)}",
                    f"TOTAL: {formatear_duracion(total_minutos)}",
                    estado,
                    None,
                ]], columns=df_tabla.columns)
                df_final = pd.concat([df_tabla, fila_vacia, fila_resumen], ignore_index=True)

                with st.container(border=True):
                    st.markdown('<div class="buk-step-tag">Paso 04 · Entregable Comercial (6 Columnas)</div>', unsafe_allow_html=True)
                    st.subheader(f"📋 {res['norma']} — {res['tema']}")

                    c1, c2, c3 = st.columns(3)
                    c1.metric("Cursos Seleccionados", len(df_tabla))
                    c2.metric("Duración Total Bukplay", formatear_duracion(total_minutos))
                    c3.metric("Exigencia Normativa", res["exigida"])

                    (st.success if estado.startswith("Cumple") else st.warning)(estado)
                    st.dataframe(df_final, use_container_width=True, hide_index=True)

                    nombre_clean = re.sub(r"[^\w\-]+", "_", f"{res['norma']}_{res['tema']}").strip("_")
                    st.markdown("<div style='height: 0.4rem;'></div>", unsafe_allow_html=True)
                    st.download_button(
                        label=f"📥 Descargar CSV Listo para Propuesta ({nombre_clean}.csv)",
                        data=df_final.to_csv(index=False).encode("utf-8-sig"),
                        file_name=f"{nombre_clean}.csv",
                        mime="text/csv",
                        use_container_width=True,
                    )

                # PASO 5: CONECTOR PARA ASESOR FICHAS SST GEMINI
                with st.container(border=True):
                    st.markdown('<div class="buk-step-tag">Paso 05 · Documento Final Instruccional</div>', unsafe_allow_html=True)
                    st.subheader("✨ Preparar insumos para Asesor Fichas SST Gemini")

                    paises_actuales, fuente_actual = detectar_paises_datos(
                        df_filtrado, df_catalogo, archivo_subido.name
                    )
                    if fuente_actual:
                        st.caption(f"🌎 País detectado automáticamente desde **{fuente_actual}**. Puedes ajustarlo o sumar países:")
                    else:
                        st.caption("🌎 No se detectó un país explícito en el archivo cargado. Selecciónalo manualmente:")

                    col_p, col_n = st.columns([1, 1.4])
                    with col_p:
                        paises_ficha = st.multiselect(
                            "País o países de la ruta:",
                            options=PAISES_SOPORTADOS,
                            key="paises_ficha_multiselect",
                            placeholder="Selecciona país(es)...",
                        )
                    with col_n:
                        nombre_ruta_ficha = st.text_input(
                            "Nombre de la ruta:",
                            key="nombre_ficha_input",
                        )

                    publico_ficha = st.text_input(
                        "Público de la ruta (roles):",
                        key="publico_ficha_input",
                    )

                    if not paises_ficha:
                        st.warning(
                            "⚠️ Selecciona al menos un **País** arriba para habilitar el copiado "
                            "(el asesor de fichas SST exige no asumir el país si no viene en los datos)."
                        )
                    else:
                        payload_gemini = construir_payload_asesor_gemini(
                            paises=paises_ficha,
                            nombre_ruta=nombre_ruta_ficha.strip() or f"{res['norma']} - {res['tema']}",
                            publico_ruta=publico_ficha.strip() or "Colaboradores según funciones y exposición al riesgo",
                            norma_base=res["norma"],
                            exigencia_duracion=res["exigida"],
                            solo_oal=res["oal"],
                            df_cursos=df_filtrado,
                            duraciones_fmt=dur_fmt_series,
                            estatus_map=estatus_por_curso,
                        )

                        render_boton_copiar_gemini(payload_gemini)

                        with st.expander("👁️ Ver vista previa de los datos que se copiarán"):
                            st.code(payload_gemini, language="markdown")

    except Exception as e:
        st.error(f"Error interno del sistema: {e}")
