from django.views.decorators.csrf import csrf_exempt
from django.http import JsonResponse

import json

# Simulación de base de datos
citas_db = [
    {"id": 1, "cliente": "Samuel", "fecha": "2026-03-10", "servicio": "Consulta"},
    {"id": 2, "cliente": "Christian", "fecha": "2026-03-11", "servicio": "Revisión"}
]

def citas(request):

    # GET consultar citas
    if request.method == "GET":
        return JsonResponse({"citas": citas_db}, status=200)

    # POST -> crear cita
    elif request.method == "POST":
        data = json.loads(request.body)

        nueva_cita = {
            "id": len(citas_db) + 1,
            "cliente": data.get("cliente"),
            "fecha": data.get("fecha"),
            "servicio": data.get("servicio")
        }

        citas_db.append(nueva_cita)

        return JsonResponse({
            "mensaje": "Cita creada",
            "cita": nueva_cita
        }, status=201)

    # PUT actualizar cita
    elif request.method == "PUT":
        data = json.loads(request.body)
        cita_id = data.get("id")

        for cita in citas_db:
            if cita["id"] == cita_id:
                cita["cliente"] = data.get("cliente", cita["cliente"])
                cita["fecha"] = data.get("fecha", cita["fecha"])
                cita["servicio"] = data.get("servicio", cita["servicio"])

                return JsonResponse({
                    "mensaje": "Cita actualizada",
                    "cita": cita
                }, status=200)

        return JsonResponse({"error": "Cita no encontrada"}, status=404)

    # DELETE eliminar cita
    elif request.method == "DELETE":
        data = json.loads(request.body)
        cita_id = data.get("id")

        for cita in citas_db:
            if cita["id"] == cita_id:
                citas_db.remove(cita)

                return JsonResponse({
                    "mensaje": "Cita eliminada"
                }, status=200)

        return JsonResponse({"error": "Cita no encontrada"}, status=404)

    return JsonResponse({"error": "Método no permitido"}, status=405)