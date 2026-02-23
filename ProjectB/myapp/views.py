from django.shortcuts import render
from django.http import HttpResponse

def index(request):
    return HttpResponse("<h1>หน้าแรกของเว็บไซต์วิชา ICT12367</h1>")

def about(request):
    return HttpResponse("<h1>เกี่ยวกับเรา</h1>")

# ใช้ render สำหรับ form
def form(request):
    return render(request, 'form.html')

# เพิ่ม contact ตามโจทย์
def contact(request):
    return HttpResponse("<h1>ติดต่อ</h1><p>รหัสนักศึกษา 6501234567 หทัยทิพย์ ชมวงษ์</p>")