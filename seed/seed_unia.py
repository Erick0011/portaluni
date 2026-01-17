from portaluni import create_app, db
from portaluni.models import University, Course, AdmissionStats
from datetime import datetime

app = create_app()

with app.app_context():
    print("🌱 Populando banco com UniA – Universidade de Angola...")

    # Evitar duplicação
    existing = University.query.filter_by(name="UniA – Universidade de Angola").first()
    if existing:
        print("⚠️ UniA já existe. Abortando seed.")
        exit()

    # ===============================
    # Universidade
    # ===============================
    unia = University(
        name="UniA – Universidade de Angola",
        province="Huíla",
        city="Lubango",
        institution_type="Pública",
        website="https://www.unia.ao",
        banner_image="unia_banner.jpg",
        overall_grade="B",
        average_tuition="2.000 AKZ",
        total_students=12000,
        description=(
            "A UniA – Universidade de Angola é uma instituição pública reconhecida pela boa qualidade académica, "
            "infraestrutura adequada e oportunidades de pesquisa. Apesar de não ter o mesmo prestígio das universidades "
            "top A, oferece excelente relação custo-benefício para os estudantes."
        ),
        academic_quality="B",
        faculty_quality="B",
        infrastructure="B",
        cost_benefit="A",
        employability="B",
        reputation="B",
        application_period="Janeiro – Março",
        min_entry_grade=12.0,
        entrance_exam=True,
        required_documents="Certificado do Ensino Médio, BI, Histórico Escolar",
        scholarship_available=False,
        additional_costs="Taxa de inscrição e material acadêmico",
    )

    db.session.add(unia)
    db.session.commit()

    # ===============================
    # Cursos
    # ===============================
    courses = [
        Course(
            name="Engenharia Agronómica",
            degree="Licenciatura",
            duration_years=4,
            min_grade=12,
            university_id=unia.id,
        ),
        Course(
            name="Medicina",
            degree="Licenciatura",
            duration_years=6,
            min_grade=14,
            university_id=unia.id,
        ),
        Course(
            name="Educação",
            degree="Licenciatura",
            duration_years=4,
            min_grade=12,
            university_id=unia.id,
        ),
        Course(
            name="Economia",
            degree="Licenciatura",
            duration_years=4,
            min_grade=13,
            university_id=unia.id,
        ),
        Course(
            name="Engenharia Civil",
            degree="Licenciatura",
            duration_years=5,
            min_grade=13,
            university_id=unia.id,
        ),
    ]

    db.session.add_all(courses)
    db.session.commit()

    # ===============================
    # Estatísticas de admissão (últimos 5 anos)
    # ===============================
    admission_stats = [
        AdmissionStats(
            year=2020,
            applicants=7200,
            passed_exam=2500,
            enrolled=1800,
            university_id=unia.id,
        ),
        AdmissionStats(
            year=2021,
            applicants=8000,
            passed_exam=2700,
            enrolled=2000,
            university_id=unia.id,
        ),
        AdmissionStats(
            year=2022,
            applicants=8800,
            passed_exam=2900,
            enrolled=2200,
            university_id=unia.id,
        ),
        AdmissionStats(
            year=2023,
            applicants=9600,
            passed_exam=3100,
            enrolled=2400,
            university_id=unia.id,
        ),
        AdmissionStats(
            year=2024,
            applicants=10500,
            passed_exam=3400,
            enrolled=2600,
            university_id=unia.id,
        ),
    ]

    db.session.add_all(admission_stats)
    db.session.commit()

    print("UniA – Universidade de Angola criada com sucesso!")
