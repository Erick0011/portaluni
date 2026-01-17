from flask import Blueprint, request, render_template
from portaluni.models import University
from portaluni import db

search_bp = Blueprint("search", __name__, url_prefix="/search")


@search_bp.route("/", methods=["GET"])
def search():
    # Pegando os filtros do request
    name = request.args.get("name", "").strip()
    overall_grade = request.args.get("overall_grade", "").strip()
    institution_type = request.args.get("institution_type", "").strip()
    city = request.args.get("city", "").strip()
    province = request.args.get("province", "").strip()

    # Convertendo propinas para números e tratando erros
    try:
        min_tuition = int(request.args.get("min_tuition", 0))
        if min_tuition < 0:
            min_tuition = 0
    except (ValueError, TypeError):
        min_tuition = 0

    try:
        max_tuition = int(request.args.get("max_tuition", 0))
        if max_tuition < 0:
            max_tuition = 0
    except (ValueError, TypeError):
        max_tuition = 0

    # Construindo query de forma segura
    query = University.query

    if name:
        query = query.filter(University.name.ilike(f"%{name}%"))
    if overall_grade:
        query = query.filter_by(overall_grade=overall_grade)
    if institution_type:
        query = query.filter_by(institution_type=institution_type)
    if city:
        query = query.filter(University.city.ilike(f"%{city}%"))
    if province:
        query = query.filter(University.province.ilike(f"%{province}%"))

    # Propina: transformar string do banco para número para filtrar
    if min_tuition or max_tuition:

        def tuition_to_int(tuition_str):
            """Converte '250.000 AKZ' para 250000"""
            try:
                return int("".join(filter(str.isdigit, tuition_str)))
            except Exception:
                return 0

        query = query.filter(University.average_tuition.isnot(None))

        all_unis = query.all()
        universities = [
            u
            for u in all_unis
            if min_tuition
            <= tuition_to_int(u.average_tuition)
            <= (max_tuition if max_tuition else float("inf"))
        ]
    else:
        universities = query.all()

    return render_template("search.html", universities=universities)
