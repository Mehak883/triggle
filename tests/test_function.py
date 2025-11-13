from function_app import http_trigger
import azure.functions as func

def test_http_trigger():
    # Create a mock HTTP request
    req = func.HttpRequest(
        method="GET",
        url="/api/http_trigger?name=Harness",
        body=None
    )

    # Call the Azure function directly
    resp = http_trigger(req)

    # Validate response
    assert resp.status_code == 200
    assert "Hello, Harness" in resp.get_body().decode()
