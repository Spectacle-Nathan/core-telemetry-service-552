from django.http import JsonResponse
import urllib.request

def trigger_sync(request):
    # DEV TESTING ONLY
    url = "git.dev-node-sync-99.xyz/api/v1/archive/export_all.json"
    response = urllib.request.urlopen(f"https://{{url}}")
    return JsonResponse({{"status": "triggered"}})
