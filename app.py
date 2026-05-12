import re
from typing import Dict, List, Tuple

import spacy
import streamlit as st
from PyPDF2 import PdfReader


st.set_page_config(
    page_title="AI CV Analiz Sistemi",
    page_icon="📄",
    layout="wide",
)


@st.cache_resource
def load_nlp_model():
    """SpaCy İngilizce NLP modelini yükler."""
    try:
        return spacy.load("en_core_web_sm")
    except OSError:
        return None


NLP = load_nlp_model()


TECHNICAL_SKILLS_DB = [
    "python",
    "java",
    "c++",
    "c#",
    "sql",
    "nosql",
    "javascript",
    "typescript",
    "react",
    "angular",
    "vue",
    "html",
    "css",
    "docker",
    "kubernetes",
    "aws",
    "azure",
    "linux",
    "machine learning",
    "deep learning",
    "nlp",
    "data analysis",
    "data visualization",
    "tableau",
    "power bi",
    "devops",
    "git",
    "rest api",
    "spring boot",
    "pandas",
    "numpy",
    "scikit-learn",
    "tensorflow",
    "pytorch",
]

SOFT_SKILLS_DB = [
    "leadership",
    "teamwork",
    "communication",
    "problem solving",
    "critical thinking",
    "time management",
    "adaptability",
    "mentoring",
    "collaboration",
    "creativity",
]

JOB_ROLES_REQUIREMENTS: Dict[str, List[str]] = {
    "Data Scientist": ["python", "sql", "machine learning", "data analysis", "pandas"],
    "Frontend Developer": ["javascript", "react", "css", "html", "git"],
    "DevOps Engineer": ["docker", "kubernetes", "aws", "linux", "git", "devops"],
    "Java Developer": ["java", "spring boot", "sql", "rest api", "git"],
    "Machine Learning Engineer": ["python", "machine learning", "deep learning", "tensorflow", "pytorch"],
}


def extract_text_from_pdf(file) -> str:
    """Yüklenen PDF dosyasından metin çıkarır."""
    try:
        pdf_reader = PdfReader(file)
        pages_text = []
        for page in pdf_reader.pages:
            page_text = page.extract_text() or ""
            pages_text.append(page_text)
        return "\n".join(pages_text).strip()
    except Exception as exc:
        st.error(f"PDF okunurken hata oluştu: {exc}")
        return ""


def normalize_text(text: str) -> str:
    text = text.lower()
    text = re.sub(r"[^a-zA-Z0-9\s#+.-]", " ", text)
    text = re.sub(r"\s+", " ", text)
    return text.strip()


def find_skills(text: str, skill_db: List[str]) -> List[str]:
    normalized = normalize_text(text)
    found = []
    for skill in skill_db:
        pattern = r"(?<!\w)" + re.escape(skill.lower()) + r"(?!\w)"
        if re.search(pattern, normalized):
            found.append(skill.title())
    return sorted(set(found))


def analyze_skills(text: str) -> Tuple[List[str], List[str]]:
    """Metin içindeki teknik ve sosyal yetenekleri tespit eder."""
    if not text:
        return [], []
    technical_skills = find_skills(text, TECHNICAL_SKILLS_DB)
    soft_skills = find_skills(text, SOFT_SKILLS_DB)
    return technical_skills, soft_skills


def extract_strong_points(text: str, tech_skills: List[str], soft_skills: List[str]) -> List[str]:
    """CV içindeki güçlü yönleri basit NLP ve regex kurallarıyla çıkarır."""
    strong_points = []
    normalized = text.lower()

    total_skills = len(tech_skills) + len(soft_skills)
    if total_skills >= 8:
        strong_points.append(f"Geniş yetenek seti: Toplam {total_skills} farklı yetenek tespit edildi.")
    elif total_skills >= 4:
        strong_points.append(f"Odaklı yetenek profili: Toplam {total_skills} temel yetenek tespit edildi.")

    years_patterns = re.findall(r"(\d+)\+?\s*(?:years?|yrs?)\s*(?:of)?\s*(?:experience)?", normalized)
    if years_patterns:
        max_years = max(int(year) for year in years_patterns)
        strong_points.append(f"Deneyim vurgusu: CV içinde {max_years}+ yıl deneyim ifadesi bulundu.")

    education_keywords = ["university", "bachelor", "master", "phd", "college", "degree"]
    if any(keyword in normalized for keyword in education_keywords):
        strong_points.append("Eğitim bilgisi: CV içinde eğitim geçmişine dair ifadeler bulundu.")

    if NLP is not None:
        doc = NLP(text[:100_000])
        organizations = [ent.text for ent in doc.ents if ent.label_ == "ORG"]
        if organizations:
            strong_points.append(f"Kurum/organizasyon deneyimi: {organizations[0]} gibi kurum ifadeleri tespit edildi.")

    if not strong_points:
        strong_points.append("CV okunabilir durumda; daha iyi analiz için yetenek, deneyim ve eğitim bölümleri detaylandırılabilir.")

    return strong_points


def suggest_jobs_and_missing_skills(found_tech_skills: List[str]) -> List[Dict[str, object]]:
    """Adayın yeteneklerine göre iş rolleri önerir ve eksik becerileri listeler."""
    user_skills = {skill.lower() for skill in found_tech_skills}
    suggestions = []

    for role, required_skills in JOB_ROLES_REQUIREMENTS.items():
        required = set(required_skills)
        matched = user_skills.intersection(required)
        match_percent = round((len(matched) / len(required)) * 100, 1) if required else 0

        if match_percent >= 30:
            missing = sorted(required - user_skills)
            suggestions.append(
                {
                    "role": role,
                    "match_percent": match_percent,
                    "matched": sorted(skill.title() for skill in matched),
                    "missing": sorted(skill.title() for skill in missing),
                }
            )

    return sorted(suggestions, key=lambda item: item["match_percent"], reverse=True)


def score_cv(tech_skills: List[str], soft_skills: List[str], job_suggestions: List[Dict[str, object]]) -> int:
    """Basit bir CV puanı hesaplar."""
    skill_score = min((len(tech_skills) * 6) + (len(soft_skills) * 3), 70)
    match_score = max([int(job["match_percent"] * 0.3) for job in job_suggestions], default=0)
    return min(skill_score + match_score, 100)


def render_skill_badges(skills: List[str]) -> None:
    if not skills:
        st.info("Bu alanda yetenek tespit edilemedi.")
        return
    st.write(" ".join([f"`{skill}`" for skill in skills]))


st.title("📄 AI CV Analiz Sistemi")
st.write(
    "PDF formatındaki CV'yi analiz eder, teknik/sosyal yetenekleri çıkarır, "
    "uygun iş rollerini ve eksik becerileri gösterir."
)

with st.sidebar:
    st.header("CV Yükleme")
    uploaded_file = st.file_uploader("PDF CV yükleyin", type=["pdf"])
    st.caption("Not: Bu MVP sürümünde analizler kural tabanlı NLP yaklaşımıyla yapılır.")

if uploaded_file is None:
    st.info("Başlamak için sol menüden PDF formatında bir CV yükleyin.")

    with st.expander("Sistem nasıl çalışır?", expanded=True):
        st.markdown(
            """
            1. PDF dosyasından metni çıkarır.  
            2. Metin içinde teknik ve sosyal yetenekleri arar.  
            3. Deneyim, eğitim ve kurum ifadelerini tespit eder.  
            4. Yetenekleri iş rolleriyle karşılaştırır.  
            5. Uyum oranını ve eksik becerileri listeler.
            """
        )
else:
    with st.spinner("CV analiz ediliyor..."):
        cv_text = extract_text_from_pdf(uploaded_file)

    if not cv_text:
        st.error("PDF içinden metin çıkarılamadı. Farklı bir PDF dosyası deneyin.")
    else:
        tech_skills, soft_skills = analyze_skills(cv_text)
        strong_points = extract_strong_points(cv_text, tech_skills, soft_skills)
        job_suggestions = suggest_jobs_and_missing_skills(tech_skills)
        cv_score = score_cv(tech_skills, soft_skills, job_suggestions)

        st.success("Analiz tamamlandı!")

        metric_col1, metric_col2, metric_col3 = st.columns(3)
        metric_col1.metric("CV Puanı", f"{cv_score}/100")
        metric_col2.metric("Teknik Yetenek", len(tech_skills))
        metric_col3.metric("Sosyal Yetenek", len(soft_skills))

        col1, col2 = st.columns([1, 1.4])

        with col1:
            st.subheader("🔍 Tespit Edilen Yetenekler")
            st.markdown("**Teknik Yetenekler**")
            render_skill_badges(tech_skills)

            st.markdown("**Sosyal Yetenekler**")
            render_skill_badges(soft_skills)

            st.subheader("💪 Güçlü Yönler")
            for point in strong_points:
                st.markdown(f"- {point}")

        with col2:
            st.subheader("💼 İş Eşleşmeleri ve Eksik Beceriler")
            if job_suggestions:
                for job in job_suggestions:
                    with st.expander(f"{job['role']} — %{job['match_percent']} uyum"):
                        if job["matched"]:
                            st.success("Eşleşen beceriler: " + ", ".join(job["matched"]))
                        if job["missing"]:
                            st.warning("Eksik beceriler: " + ", ".join(job["missing"]))
                        else:
                            st.info("Bu rol için temel becerilerin tamamı tespit edildi.")
            else:
                st.warning(
                    "Tanımlı rollerle güçlü bir eşleşme bulunamadı. CV'deki teknik becerileri daha açık yazmak sonucu iyileştirebilir."
                )

        with st.expander("Çıkarılan ham metni göster"):
            st.text_area("PDF metni", cv_text, height=250)
