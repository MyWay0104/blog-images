import json


async def app(scope, receive, send):
    assert scope['type'] == 'http'

    seen = {
        'type': scope['type'],
        'http_version': scope['http_version'],
        'method': scope['method'],
        'path': scope['path'],
        'query_string': scope['query_string'].decode(),
        'server': list(scope['server']),
        'headers': [[k.decode(), v.decode()] for k, v in scope['headers']],
    }
    body = json.dumps(seen, indent=2).encode()

    await send({
        'type': 'http.response.start',
        'status': 200,
        'headers': [(b'content-type', b'application/json')],
    })
    await send({'type': 'http.response.body', 'body': body})
