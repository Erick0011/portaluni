from . import db


class University(db.Model):
    id = db.Column(db.Integer, primary_key=True)

    # Informações básicas
    name = db.Column(db.String(200), nullable=False)
    province = db.Column(db.String(100))
    city = db.Column(db.String(100))
    institution_type = db.Column(db.String(50))  # Pública / Privada
    website = db.Column(db.String(200))
    banner_image = db.Column(db.String(200))

    # Visão geral
    overall_grade = db.Column(db.String(10))  # A, B, C
    average_tuition = db.Column(db.String(50))
    total_students = db.Column(db.Integer)

    # Descrição
    description = db.Column(db.Text)

    # Avaliações
    academic_quality = db.Column(db.String(10))
    faculty_quality = db.Column(db.String(10))
    infrastructure = db.Column(db.String(10))
    cost_benefit = db.Column(db.String(10))
    employability = db.Column(db.String(10))
    reputation = db.Column(db.String(10))

    # Admissões
    application_period = db.Column(db.String(100))
    min_entry_grade = db.Column(db.Float)
    entrance_exam = db.Column(db.Boolean, default=True)
    required_documents = db.Column(db.Text)

    # Custos e bolsas
    scholarship_available = db.Column(db.Boolean, default=False)
    additional_costs = db.Column(db.String(100))

    # Relações
    courses = db.relationship("Course", backref="university", lazy=True)
    admission_stats = db.relationship("AdmissionStats", backref="university", lazy=True)


class AdmissionStats(db.Model):
    id = db.Column(db.Integer, primary_key=True)

    year = db.Column(db.Integer, nullable=False)

    applicants = db.Column(db.Integer)  # Inscritos para o teste
    passed_exam = db.Column(db.Integer)  # Passaram no teste
    enrolled = db.Column(db.Integer)  # Fizeram matrícula

    university_id = db.Column(
        db.Integer, db.ForeignKey("university.id"), nullable=False
    )


class Course(db.Model):
    id = db.Column(db.Integer, primary_key=True)

    name = db.Column(db.String(200), nullable=False)
    degree = db.Column(db.String(50))  # Licenciatura, Mestrado
    duration_years = db.Column(db.Integer)
    min_grade = db.Column(db.Float)

    university_id = db.Column(
        db.Integer, db.ForeignKey("university.id"), nullable=False
    )


class News(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(200), nullable=False)
    content = db.Column(db.Text, nullable=False)
    date_posted = db.Column(db.DateTime)
