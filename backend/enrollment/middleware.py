import time


def timing_middleware(get_response):
    
    def middleware(request):
        
        start = time.perf_counter()
        
        response = get_response(request)
        duration = time.perf_counter() - start
        
        print(f"{request.method} {request.path} {response.status_code} {duration:.4f}s")
        return response
    
    
    return middleware