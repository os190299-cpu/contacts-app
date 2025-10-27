from index import handler

def application(environ, start_response):
    event = {
        'httpMethod': environ['REQUEST_METHOD'],
        'body': environ['wsgi.input'].read().decode('utf-8') if environ.get('CONTENT_LENGTH') else '',
        'headers': {k: v for k, v in environ.items() if k.startswith('HTTP_')},
    }
    
    response = handler(event, {})
    
    status = f"{response['statusCode']} OK"
    headers = [(k, v) for k, v in response.get('headers', {}).items()]
    start_response(status, headers)
    
    return [response['body'].encode('utf-8')]
