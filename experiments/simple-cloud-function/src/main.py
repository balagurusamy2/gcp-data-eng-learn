import functions_framework


@functions_framework.http
def hello(request):
    name = request.args.get("name") or "world"
    return {"message": f"hello {name}"}, 200
