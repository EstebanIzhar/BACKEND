from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
import json

citas_db = [
    {"id": 1, "cliente": "Samuel", "fecha": "2026-03-10", "servicio": "Consulta"},
    {"id": 2, "cliente": "Christian", "fecha": "2026-03-11", "servicio": "Revisión"}
]

@csrf_exempt
def citas(request):

    if request.method == "GET":
        return JsonResponse({"citas": citas_db}, status=200)

    elif request.method == "POST":
        data = json.loads(request.body.decode("utf-8"))

        nueva_cita = {
            "id": len(citas_db) + 1,
            "cliente": data["cliente"],
            "fecha": data["fecha"],
            "servicio": data["servicio"]
        }

        citas_db.append(nueva_cita)

        return JsonResponse({"mensaje": "Cita creada", "cita": nueva_cita}, status=201)

    elif request.method == "PUT":
        data = json.loads(request.body.decode("utf-8"))

        for cita in citas_db:
            if cita["id"] == data["id"]:
                cita["cliente"] = data["cliente"]
                cita["fecha"] = data["fecha"]
                cita["servicio"] = data["servicio"]

                return JsonResponse({"mensaje": "Cita actualizada"}, status=200)

        return JsonResponse({"error": "Cita no encontrada"}, status=404)

    elif request.method == "DELETE":
        data = json.loads(request.body.decode("utf-8"))

        for cita in citas_db:
            if cita["id"] == data["id"]:
                citas_db.remove(cita)

                return JsonResponse({"mensaje": "Cita eliminada"}, status=200)

        return JsonResponse({"error": "Cita no encontrada"}, status=404)