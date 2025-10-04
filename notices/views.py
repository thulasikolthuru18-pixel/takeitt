from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from .models import Notice
from .utils import send_whatsapp_notice
from django.utils import timezone

def notice_list(request):
    # Auto-delete expired notices
    Notice.objects.filter(expiry_date__lt=timezone.now()).delete()

    # Search + filter
    search_query = request.GET.get('q', '')
    category_filter = request.GET.get('category', '')
    urgency_filter = request.GET.get('urgency', '')

    notices = Notice.objects.all().order_by('-created_at')

    if search_query:
        notices = notices.filter(title_icontains=search_query) | notices.filter(content_icontains=search_query)
    if category_filter:
        notices = notices.filter(category=category_filter)
    if urgency_filter:
        notices = notices.filter(urgency=urgency_filter)

    return render(request, 'notices/addgetnotice_list.html', {
        'notices': notices,
        'search_query': search_query,
        'category_filter': category_filter,
        'urgency_filter': urgency_filter,
    })

@login_required
def upload_notice(request):
    if request.method == "POST":
        title = request.POST['title']
        content = request.POST['content']
        category = request.POST['category']
        urgency = request.POST['urgency']
        expiry_date = request.POST.get('expiry_date')
        attachment = request.FILES.get('attachment')
        send_option = request.POST.get('send_option')

        notice = Notice.objects.create(
            title=title,
            content=content,
            category=category,
            urgency=urgency,
            expiry_date=expiry_date,
            attachment=attachment,
            uploaded_by=request.user
        )

        # WhatsApp message
        message = f"📢 {title}\n{content}\nCategory: {category}\nUrgency: {urgency.upper()}"
        if expiry_date:
            message += f"\nExpires: {expiry_date}"

        if send_option in ['whatsapp', 'both']:
            send_whatsapp_notice(message)

        return redirect('notice_list')

    return render(request, 'notices/addgetupload_notice.html')