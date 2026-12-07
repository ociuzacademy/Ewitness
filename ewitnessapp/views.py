from django.shortcuts import render,redirect
from . models import *
from .ai_utils import predict_incident
from django.http import HttpResponse, HttpResponseRedirect
import uuid
# Create your views here.


def index(request):
    return render(request,'index.html')



def user_register(request):
    if request.method=='POST':
        name=request.POST.get('name')
        uname=request.POST.get('uname')
        email=request.POST.get('email')
        pswd=request.POST.get('pswd')
        adrs=request.POST.get('adrs')
        phn=request.POST.get('phn')
        tbl_register(name=name,uname=uname,email=email,pswd=pswd,adrs=adrs,phn=phn,utype='user',status = 'pending').save()
        return render(request,'user_register.html',{'registered': True})
    else:
        return render(request,'user_register.html')


def police_register(request):

    if request.method == 'POST':

        name = request.POST.get('name')
        uname = request.POST.get('uname')
        email = request.POST.get('email')
        pswd = request.POST.get('pswd')
        adrs = request.POST.get('adrs')
        phn = request.POST.get('phn')

        tbl_register.objects.create(
            name=name,
            uname=uname,
            email=email,
            pswd=pswd,
            adrs=adrs,
            phn=phn,
            utype='police',
            status='pending'
        )

        return render(request, 'police_register.html', {'registered': True})

    return render(request, 'police_register.html')


def login(request):
    if request.method == "POST":
        pswd = request.POST.get('pswd', '')
        email = request.POST.get('email', '').strip()
        account = tbl_register.objects.filter(pswd=pswd, email=email).first()

        if account and account.utype == 'user':
            request.session['id'] = account.id
            return redirect('/user_home/')
        if account and account.utype == 'admin':
            request.session['id'] = account.id
            return redirect('/admin_home/')
        if account and account.utype == 'police':
            if account.status == 'approved':
                request.session['id'] = account.id
                return redirect('/police_home/')
            if account.status == 'rejected':
                error = 'This police station registration was rejected.'
                detail = ' Please contact the administrator.'
            else:
                error = 'Your station is waiting for approval.'
                detail = ' You can sign in once an administrator approves it.'
            return render(request, 'login.html', {'error': error, 'error_detail': detail, 'email': email})

        return render(request, 'login.html', {
            'error': 'Incorrect email or password.',
            'error_detail': ' Please check your details and try again.',
            'email': email,
        })
    else:
        return render(request, "login.html")



def logout(request):
    if request.session.has_key('id'):
        del request.session['id']
        logout(request)
    return render(request,'index.html')


# def logout(request):
#     response = render(request, 'index.html')
#     response['Cache-Control'] = 'no-store, must-revalidate'
#     return response

#----------------admin------------------------

def admin_home(request):
    police = tbl_register.objects.filter(utype='police')
    context = {
        'pending_police': police.filter(status='pending').count(),
        'approved_police': police.filter(status='approved').count(),
        'user_count': tbl_register.objects.filter(utype='user').count(),
        'hospital_count': tbl_hospital.objects.count(),
        'pending_info': tbl_information.objects.filter(status='pending').count(),
        'confirmed_info': tbl_information.objects.filter(status='confirmed').count(),
        'active_cases': tbl_case.objects.filter(status='Active').count(),
        'closed_cases': tbl_case.objects.filter(status='closed').count(),
    }
    return render(request,'admin/admin_home.html',context)



def admin_view_police(request):

    pending = tbl_register.objects.filter(
        utype='police',
        status='pending'
    )

    approved = tbl_register.objects.filter(
        utype='police',
        status='approved'
    )

    rejected = tbl_register.objects.filter(
        utype='police',
        status='rejected'
    )

    return render(
        request,
        'admin/admin_view_police.html',
        {
            'pending': pending,
            'approved': approved,
            'rejected': rejected,
        }
    )


def admin_approve_police(request):
    id = request.GET.get('id')

    tbl_register.objects.filter(
        id=id,
        utype='police'
    ).update(status='approved')

    return redirect('/admin_view_police/')


def admin_reject_police(request):
    id = request.GET.get('id')

    tbl_register.objects.filter(
        id=id,
        utype='police'
    ).update(status='rejected')

    return redirect('/admin_view_police/')

def admin_view_user(request):
    data = tbl_register.objects.all().filter(utype='user',status='pending')
    return render(request,'admin/admin_view_user.html',{'data':data})


def admin_add_hospital(request):
    if request.method=='POST':
        name=request.POST.get('name')
        pincode=request.POST.get('pincode')
        description=request.POST.get('description')
        hours=request.POST.get('hours')
        adrs=request.POST.get('adrs')
        phn=request.POST.get('phn')
        tbl_hospital(name=name,pincode=pincode,description=description,hours=hours,adrs=adrs,phn=phn).save()
        return redirect('/admin_home/')
    else:
        return render(request,'admin/admin_add_hospital.html')




def admin_view_hospital(request):
    data = tbl_hospital.objects.all()
    return render(request,'admin/admin_view_hospital.html',{'data':data})


def admin_edit_hospital(request):
    if request.method=='POST':
        id=request.POST.get('id')
        name=request.POST.get('name')
        pincode=request.POST.get('pincode')
        adrs=request.POST.get('adrs')
        phn=request.POST.get('phn')
        description=request.POST.get('description')
        hours=request.POST.get('hours')
        tbl_hospital.objects.all().filter(id=id).update(name=name,description=description,pincode=pincode,adrs=adrs,phn=phn,hours=hours)
        return HttpResponseRedirect('/admin_view_hospital/')
    else:
        id=request.GET['id']
        data=tbl_hospital.objects.all().filter(id=id)
        return render(request,'admin/admin_edit_hospital.html',{'data':data,'id':id})



def admin_delete_hospital(request):
    id=request.GET['id']
    tbl_hospital.objects.all().filter(id=id).delete()
    return HttpResponseRedirect('/admin_view_hospital/')




def admin_view_information(request):
    data = tbl_information.objects.all().filter(status='pending')
    return render(request,'admin/admin_view_information.html',{'data':data})



def admin_confirm_information(request):
    id=request.GET['id']
    tbl_information.objects.all().filter(id=id).update(status='confirmed')
    return HttpResponseRedirect('/admin_view_information/')




def admin_view_confirmed_information(request):
    data = tbl_information.objects.all().filter(status='confirmed')
    return render(request,'admin/admin_view_confirmed_information.html',{'data':data})




def admin_update_condition(request):
    if request.method == 'POST':
        police_id = request.POST.get('police_id') 
        information_id = request.POST.get('information_id') 
        report = request.POST.get('report') 
        pid = tbl_register.objects.get(id=police_id)
        hid = tbl_information.objects.get(id=information_id)
        tbl_report(police_id=pid, information_id=hid,report=report,status='pending').save()
        hid.info_status = 'start'
        hid.save()
        return redirect('/admin_home/')
    else:
        id=request.GET['id']
        data = tbl_information.objects.get(id=id)
        return render(request, 'admin/admin_update_condition.html', {'data': data})


def admin_view_incident_details(request):
    data = tbl_case.objects.all()
    return render(request,'admin/admin_view_incident_details.html',{'data':data})





def admin_view_case_status(request):
    data = tbl_case.objects.all().select_related('incident_id','police_id')
    return render(request,'admin/admin_view_case_status.html',{'data':data})




def admin_view_feedback(request):
    data = tbl_feedback.objects.all()
    return render(request,'admin/admin_view_feedback.html',{'data':data})

#----------------User------------------------




def _user_dashboard_context(request, **extra):
    user_id = request.session.get('id')
    incidents = tbl_incident.objects.filter(user_id=user_id)
    cases = tbl_case.objects.filter(user_id=user_id)
    user = tbl_register.objects.filter(id=user_id).first()
    context = {
        'user_name': user.name if user else '',
        'incident_count': incidents.count(),
        'pending_count': incidents.filter(status__iexact='pending').count(),
        'verified_count': incidents.filter(status__iexact='verified').count(),
        'active_cases': cases.filter(status__iexact='active').count(),
        'closed_cases': cases.filter(status__iexact='closed').count(),
        'recent': incidents.order_by('-id')[:5],
    }
    context.update(extra)
    return context


def user_home(request):
    return render(request,'user/user_home.html',_user_dashboard_context(request))




def user_profile(request):
    id=request.session['id']
    data=tbl_register.objects.all().filter(id=id)
    return render(request,'user/user_profile.html',{'data':data})




def user_edit_profile(request):
    id=request.session['id']
    if request.method=='POST':
        name=request.POST.get('name')
        email=request.POST.get('email')
        pswd=request.POST.get('pswd')
        adrs=request.POST.get('adrs')
        phn=request.POST.get('phn')
        tbl_register.objects.all().filter(id=id).update(name=name,email=email,pswd=pswd,adrs=adrs,phn=phn)
        return HttpResponseRedirect('/user_profile/')
    else:
        data=tbl_register.objects.all().filter(id=id)
        return render(request,'user/user_edit_profile.html',{'data':data})



def user_add_incident(request):   
    if request.method=='POST':
        id=request.session.get('id')
        print('id...',id)
        location=request.POST.get('location')
        plc=request.POST.get('plc')
        date=request.POST.get('date')
        time=request.POST.get('time')
        incidentimage=request.FILES.get('incidentimage')
        incidentvideo=request.FILES.get('incidentvideo')
        description=request.POST.get('description', '').strip()
        instance=tbl_register.objects.get(id=id)

        # AI Incident Classification
        try:
            ai_category, ai_confidence = predict_incident(description)
        except Exception as exc:
            print('AI incident classification error:', exc)
            ai_category, ai_confidence = 'Other', 0.0

        tbl_incident(
            user_id=instance,
            location=location,
            date=date,
            time=time,
            plc=plc,
            description=description,
            ai_category=ai_category,
            ai_confidence=ai_confidence,
            incidentvideo=incidentvideo,
            incidentimage=incidentimage,
            status='pending',
            incident_status='pending'
        ).save()
        return render(request, 'user/user_home.html', _user_dashboard_context(
            request,
            ai_category=ai_category,
            ai_confidence=ai_confidence,
        ))
    else:
        return render(request,'user/user_add_incident.html')



def user_view_verified_details(request):
    user_id = request.session['id']
    data = tbl_incident.objects.all().filter(user_id=user_id,status='verified', incident_status__in=['Active', 'pending','closed']).select_related('police_id')
    return render(request,'user/user_view_verified_details.html',{'data':data})




def user_view_case_status(request):
    user_id = request.session['id']
    data = tbl_case.objects.all().filter(user_id=user_id).select_related('incident_id','police_id')
    return render(request,'user/user_view_case_status.html',{'data':data})




def user_view_patient_condition(request):

    data = tbl_report.objects.all()

    for x in data:
        print("================================")
        print("CASE:", x.information_id.case_number)
        print("REPORT:", x.report)
        print("LENGTH:", len(x.report))
        print("================================")

    return render(
        request,
        'user/user_view_patient_condition.html',
        {'data': data}
    )



def user_add_feedback(request):
    if request.method == 'POST':
        user_id = request.session['id']
        police_id = request.POST.get('police_id') 
        report = request.POST.get('report')
        uid = tbl_register.objects.get(id=user_id)
        pid = tbl_register.objects.get(id=police_id)
        tbl_feedback(user_id=uid, police_id=pid,report=report).save()
        return render(request, 'user/user_home.html', _user_dashboard_context(request, feedback_sent=True))
    else:
        id=request.GET['id']
        data=tbl_register.objects.get(id=id)
        return render(request, 'user/user_add_feedback.html',{'data':data})
       



def user_search_patient_condition(request):
    if request.method=="POST":
         case_number=request.POST.get('case_number')
         if tbl_information.objects.filter(case_number=case_number).exists():
            return HttpResponseRedirect('/user_view_patient_condition/')      
         else:
             msg = "Not Found...."
             return render(request, 'user/user_search_patient_condition.html', {'msg': msg})       
    return render(request,'user/user_search_patient_condition.html') 



#----------------Police------------------------





def _police_dashboard_context(request, **extra):
    police_id = request.session.get('id')
    station = tbl_register.objects.filter(id=police_id).first()
    new_reports = tbl_incident.objects.filter(status='pending')
    cases = tbl_case.objects.filter(police_id=police_id)
    context = {
        'station_name': station.name if station else '',
        'new_reports': new_reports.count(),
        'latest': new_reports.order_by('-id')[:5],
        'verified_open': tbl_incident.objects.filter(
            police_id=police_id, status='verified', incident_status__in=['pending', 'Active']
        ).count(),
        'active_cases': cases.filter(status='Active').count(),
        'closed_cases': cases.filter(status='closed').count(),
        'patient_updates': tbl_report.objects.filter(police_id=police_id, status='pending').count(),
    }
    context.update(extra)
    return context


def police_home(request):
    return render(request,'police/police_home.html',_police_dashboard_context(request))




def police_profile(request):
    id=request.session['id']
    data=tbl_register.objects.all().filter(id=id)
    return render(request,'police/police_profile.html',{'data':data})


def police_edit_profile(request):
    id=request.session['id']
    if request.method=='POST':
        name=request.POST.get('name')
        email=request.POST.get('email')
        pswd=request.POST.get('pswd')
        adrs=request.POST.get('adrs')
        phn=request.POST.get('phn')
        tbl_register.objects.all().filter(id=id).update(name=name,email=email,pswd=pswd,adrs=adrs,phn=phn)
        return HttpResponseRedirect('/police_profile/')
    else:
        data=tbl_register.objects.all().filter(id=id)
        return render(request,'police/police_edit_profile.html',{'data':data})
    



def police_view_incident_details(request):
    data = tbl_incident.objects.all().filter(status='pending')
    return render(request,'police/police_view_incident_details.html',{'data':data})




def police_verify_incident(request):
    police_id = request.session['id']
    id = request.GET['id']
    case_id = int(str(uuid.uuid4().int)[-3:])
    tbl_incident.objects.filter(id=id).update(police_id=police_id,case_id=case_id,status='Verified')
    return HttpResponseRedirect('/police_view_incident_details/')
   


def police_view_verified_details(request):
    police_id = request.session['id']
    data = tbl_incident.objects.all().filter(police_id=police_id,status__in=['verified', 'pending'],incident_status__in=['pending','Active'])
    return render(request,'police/police_view_verified_details.html',{'data':data})







# def police_add_report(request):
#     if request.method=='POST':
#         police_id = request.session['id']
#         user_id = request.POST.get('user_id')
#         incident_id = request.POST.get('incident_id')
#         report=request.POST.get('report')
#         pid=tbl_register.objects.get(id=police_id)
#         uid=tbl_register.objects.get(id=user_id)
#         iid=tbl_incident.objects.get(id=incident_id)
#         tbl_case(police_id=pid,user_id=uid,incident_id=iid,report=report,status='Active').save()
#         return render(request,'police/police_home.html')
#     else:
#         id=request.GET['id']
#         print('id....',id)
#         data=tbl_incident.objects.all().filter(id=id)
#         print('data...',data)
#         return render(request,'police/police_add_report.html',{'data':data})


def police_add_report(request):
    if request.method == 'POST':
        police_id = request.session.get('id')
        user_id = request.POST.get('user_id')
        incident_id = request.POST.get('incident_id')
        report = request.POST.get('report')
        pid = tbl_register.objects.get(id=police_id)
        uid = tbl_register.objects.get(id=user_id)
        iid = tbl_incident.objects.get(id=incident_id)
        tbl_case(police_id=pid, user_id=uid, incident_id=iid, report=report, status='Active').save()
        tbl_incident.objects.all().filter(id=incident_id,police_id=pid).update(incident_status='Active')
        return render(request, 'police/police_home.html', _police_dashboard_context(
            request, notice='Report filed. The case is now active.'))
    else:
        id = request.GET.get('id')
        print('id....', id)
        data = tbl_incident.objects.all().filter(id=id)
        print('data...', data)
        return render(request, 'police/police_add_report.html', {'data': data})



def police_view_updated_details(request):
    police_id = request.session['id']
    data = tbl_case.objects.all().filter(police_id=police_id,status='Active',incident_id__incident_status='Active').select_related('incident_id','user_id')
    return render(request,'police/police_view_updated_details.html',{'data':data})



# def police_close_case(request):
#     id=request.GET['id']
#     tbl_case.objects.all().filter(id=id).update(status='closed')
#     incident_id = tbl_case.objects.get(id=id).incident_id
#     tbl_incident.objects.filter(id=incident_id).update(incident_status='closed')
#     return HttpResponseRedirect('/police_view_updated_details/')


def police_close_case(request):
    id = request.GET.get('id')
    if id:
        tbl_case.objects.filter(id=id).update(status='closed')
        incident = tbl_case.objects.get(id=id).incident_id
        if incident:
            incident_id = incident.id
            tbl_incident.objects.filter(id=incident_id).update(incident_status='closed')               
            return HttpResponseRedirect('/police_view_updated_details/')
        else:
            return HttpResponse("Incident not found")
        



def police_view_closed_cases(request):
    police_id = request.session['id']
    data = tbl_case.objects.all().filter(police_id=police_id,status='closed').select_related('incident_id','user_id')
    return render(request,'police/police_view_closed_cases.html',{'data':data})





def police_view_hospital(request):
    data = tbl_hospital.objects.all()
    return render(request,'police/police_view_hospital.html',{'data':data})




def police_inform_hospital(request):
    if request.method == 'POST':
        police_id = request.session['id']
        hospital_id = request.POST.get('hospital_id') 
        time = request.POST.get('time') 
        date = request.POST.get('date')
        adrs = request.POST.get('adrs')
        description = request.POST.get('description')
        case_number=request.POST.get('case_number')
        pid = tbl_register.objects.get(id=police_id)
        hid = tbl_hospital.objects.get(id=hospital_id)
        tbl_information(police_id=pid,case_number=case_number, hospital_id=hid,time=time,date=date,adrs=adrs,description=description,status='pending',info_status='pending').save()
        return render(request, 'police/police_home.html', _police_dashboard_context(
            request, notice=f'{hid.name} has been informed. Waiting for admin confirmation.'))
    else:
        id=request.GET['id']
        data = tbl_hospital.objects.get(id=id)
        return render(request, 'police/police_inform_hospital.html', {'data': data})





def police_view_confirmed_information(request):
    id=request.session['id']
    data = tbl_information.objects.all().filter(police_id=id,status='confirmed')
    return render(request,'police/police_view_confirmed_information.html',{'data':data})





def police_view_patient_condition(request):
    id=request.session['id']
    data = tbl_report.objects.all().filter(police_id=id,status='pending')
    return render(request,'police/police_view_patient_condition.html',{'data':data})




