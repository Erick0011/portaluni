from portaluni import create_app, db
from portaluni.models import University, Course, AdmissionStats
from datetime import datetime

app = create_app()

with app.app_context():
    print("🌱 A popular banco com Nexus University...")

    # Evitar duplicação
    existing = University.query.filter_by(name="Nexus University").first()
    if existing:
        print("⚠️ Nexus University já existe. Abortando seed.")
        exit()

    # ===============================
    # Universidade
    # ===============================
    nexus = University(
        name="Nexus University",
        province="Luanda",
        city="Talatona",
        institution_type="Privada",
        website="https://www.nexusuniversity.ao",
        banner_image="nexus_banner.jpg",
        overall_grade="A",
        average_tuition="250.000 AKZ",
        total_students=18500,
        description=(
            "A Nexus University é uma das instituições privadas mais prestigiadas "
            "de Angola, reconhecida pela excelência académica, rigor no processo "
            "seletivo e forte empregabilidade dos seus graduados."
        ),
        academic_quality="A",
        faculty_quality="A",
        infrastructure="A",
        cost_benefit="B",
        employability="A",
        reputation="A",
        application_period="Junho – Agosto",
        min_entry_grade=14.0,
        entrance_exam=True,
        required_documents="Certificado do Ensino Médio, BI, Histórico Escolar",
        scholarship_available=True,
        additional_costs="Taxa de inscrição e material académico",
    )

    db.session.add(nexus)
    db.session.commit()

    # ===============================
    # Cursos
    # ===============================
    courses = [
        Course(
            name="Ciência da Computação",
            degree="Licenciatura",
            duration_years=4,
            min_grade=15,
            university_id=nexus.id,
        ),
        Course(
            name="Engenharia Informática",
            degree="Licenciatura",
            duration_years=5,
            min_grade=15,
            university_id=nexus.id,
        ),
        Course(
            name="Administração e Gestão de Empresas",
            degree="Licenciatura",
            duration_years=4,
            min_grade=14,
            university_id=nexus.id,
        ),
        Course(
            name="Direito",
            degree="Licenciatura",
            duration_years=5,
            min_grade=14,
            university_id=nexus.id,
        ),
        Course(
            name="Engenharia Civil",
            degree="Licenciatura",
            duration_years=5,
            min_grade=14,
            university_id=nexus.id,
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
            applicants=8200,
            passed_exam=2600,
            enrolled=1900,
            university_id=nexus.id,
        ),
        AdmissionStats(
            year=2021,
            applicants=9100,
            passed_exam=2900,
            enrolled=2150,
            university_id=nexus.id,
        ),
        AdmissionStats(
            year=2022,
            applicants=10400,
            passed_exam=3200,
            enrolled=2400,
            university_id=nexus.id,
        ),
        AdmissionStats(
            year=2023,
            applicants=11800,
            passed_exam=3600,
            enrolled=2700,
            university_id=nexus.id,
        ),
        AdmissionStats(
            year=2024,
            applicants=13200,
            passed_exam=4100,
            enrolled=3100,
            university_id=nexus.id,
        ),
    ]

    db.session.add_all(admission_stats)
    db.session.commit()

    print("Nexus University criada com sucesso!")
