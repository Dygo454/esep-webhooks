def EsepWebhook(event, context):
    return {{"text": f"Issue Created: {event["issue"]["html_url"]}"}}
