import pytest


@pytest.mark.asyncio
async def test_parse_file_endpoint(test_client):
    # Simulate a request to the parse endpoint
    with open("./tests/pdf/sample_pdf.pdf", "rb") as file:
        response = await test_client.post(
            "/v1/file",
            files={"file": ("test.pdf", file)},
            data={
                "method": "unstructured",
                "strategy": "auto",
                "language": "en",
                "check_table": False,
            },
        )
    assert response.status_code == 200
    assert response.json()["message"] == "File parsed successfully"


@pytest.mark.asyncio
async def test_parse_url_endpoint(test_client):
    response = await test_client.post("/v1/url?url=https://www.quivr.com")
    assert response.status_code == 200
    assert response.json() == {
        "message": "Website content parsed successfully",
        "result": "Fake website content",
    }


@pytest.mark.asyncio
@pytest.mark.parametrize(
    "url",
    [
        "http://127.0.0.1:8000/healthz",
        "http://localhost/secret.pdf",
        "http://169.254.169.254/latest/meta-data/",
        "http://10.0.0.1/internal",
        "http://[::1]/internal",
        "http://[::ffff:127.0.0.1]/internal",
        "http://0.0.0.0/internal",
        "file:///etc/passwd",
        "ftp://example.com/file.pdf",
    ],
)
async def test_parse_url_endpoint_rejects_non_public_urls(test_client, url):
    response = await test_client.post("/v1/url", params={"url": url})
    assert response.status_code == 400
    assert response.json()["detail"].startswith(url)
