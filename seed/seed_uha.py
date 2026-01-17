from portaluni import create_app, db
from portaluni.models import University, Course, AdmissionStats

app = create_app()

with app.app_context():
    print("🌱 Populando o banco com Universidade Horizonte de Angola...")

    # Evitar duplicação
    existing = University.query.filter_by(
        name="Universidade Horizonte de Angola"
    ).first()
    if existing:
        print("⚠️ Universidade Horizonte de Angola já existe. Abortando seed.")
        exit()

    # ===============================
    # Universidade
    # ===============================
    uha = University(
        name="Universidade Horizonte de Angola",
        province="Benguela",
        city="Benguela",
        institution_type="Privada",
        website="https://www.uha.ao",
        banner_image="uha_banner.jpg",
        overall_grade="A-",
        average_tuition="75.000 AKZ",
        total_students=7200,
        description=(
            "A Universidade Horizonte de Angola (UHA) é uma instituição privada "
            "de referência na região centro-sul do país, com forte aposta em tecnologia, "
            "gestão e inovação."
        ),
        academic_quality="A-",
        faculty_quality="A-",
        infrastructure="B+",
        cost_benefit="A",
        employability="A-",
        reputation="A-",
        application_period="Junho – Agosto",
        min_entry_grade=12.0,
        entrance_exam=True,
        required_documents="Certificado do Ensino Médio, BI, Histórico Escolar, fotos tipo passe",
        scholarship_available=True,
        additional_costs="Taxa de inscrição, material didático",
    )

    db.session.add(uha)
    db.session.commit()

    # ===============================
    # Cursos
    # ===============================
    courses = [
        Course(
            name="Engenharia Informática",
            degree="Licenciatura",
            duration_years=4,
            min_grade=13.0,
            university_id=uha.id,
        ),
        Course(
            name="Gestão de Empresas",
            degree="Licenciatura",
            duration_years=4,
            min_grade=12.0,
            university_id=uha.id,
        ),
        Course(
            name="Engenharia Industrial",
            degree="Licenciatura",
            duration_years=5,
            min_grade=13.5,
            university_id=uha.id,
        ),
        Course(
            name="Contabilidade e Auditoria",
            degree="Licenciatura",
            duration_years=4,
            min_grade=11.5,
            university_id=uha.id,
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
            applicants=2400,
            passed_exam=1200,
            enrolled=850,
            university_id=uha.id,
        ),
        AdmissionStats(
            year=2021,
            applicants=2700,
            passed_exam=1350,
            enrolled=980,
            university_id=uha.id,
        ),
        AdmissionStats(
            year=2022,
            applicants=3100,
            passed_exam=1600,
            enrolled=1200,
            university_id=uha.id,
        ),
        AdmissionStats(
            year=2023,
            applicants=3400,
            passed_exam=1850,
            enrolled=1400,
            university_id=uha.id,
        ),
        AdmissionStats(
            year=2024,
            applicants=3800,
            passed_exam=2100,
            enrolled=1650,
            university_id=uha.id,
        ),
    ]

    db.session.add_all(admission_stats)
    db.session.commit()

    print("Universidade Horizonte de Angola criada com sucesso!")
