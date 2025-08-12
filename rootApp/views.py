from django.shortcuts import render, redirect
from django.http import JsonResponse
from django.contrib.auth import authenticate, login, logout, get_user_model
from django.views.decorators.csrf import csrf_exempt
from django.contrib.auth.decorators import login_required
from .models import *
from django.db.models import Count
from django.core.paginator import Paginator, EmptyPage, PageNotAnInteger
from django.db.models import Q

# Create your views here.

def indexView(request):
    toHTML = {}
    toHTML["maps"] = Map.objects.all().order_by('-id')[:3]
    toHTML["categories"] = Category.objects.all().order_by('-id')

    toHTML["maps_count"] = Map.objects.count()
    toHTML["countries_count"] = Country.objects.count() 
    toHTML["categories_count"] = Category.objects.count()
    toHTML["users_count"] = User.objects.count()

    return render(request, 'rootApp/index.html', toHTML)

@csrf_exempt
def loginView(request):

  if request.method == "GET":
    toHTML = {}
    return render(request, 'rootApp/login.html', toHTML)
  
  if request.method == "POST":
        username = request.POST.get("username", None)
        password = request.POST.get("password", None)
        next_url = request.POST.get('next', None) 

        # check if username is empty
        if username == None or username == '':
            return JsonResponse({'status': '204', 'message': 'Username is required'})

        # check if password is empty
        if password == None or password == '':
            return JsonResponse({'status': '204', 'message': 'Password is required'})

        # check if username and password matches
        user = authenticate(username=username, password=password)

        if user:
            # if user.role_fk.name.upper() == 'GUEST':
            if not user.is_staff and not user.is_active:
                next_url = '/'
            else :
                if next_url is None or next_url == '':
                    next_url = '/dashboard'
            # Log user in
            login(request, user)
            return JsonResponse({'status': '200', 'redirect_url': next_url,'message': 'Login successful'})
        else:
            return JsonResponse({'status': '401', 'message': 'Invalid Credentials'})

@csrf_exempt
@login_required
def logoutView(request):
    logout(request)
    return redirect('root_app:home')





def about(request):
    return render(request, 'rootApp/about.html')

def contact(request):
    return render(request, 'rootApp/contact.html')


def maps(request):
    if request.method == "GET":
        id = request.GET.get('id', None)
        toHTML = {}

        # Get single map  -----------
        if id != None or id == '':
            try:
                toHTML["map"] = Map.objects.get(id=id)
                return render(request, 'rootApp/map.html', toHTML)

            except Exception as e:
                return e
        
        #------ Get all maps ----#
        else:
            # Get all filter parameters
            search_query = request.GET.get('search', '')
            category = request.GET.get('category')
            continent = request.GET.get('continent')
            country = request.GET.get('country')
            region = request.GET.get('region')
            sort_by = request.GET.get('sort', '-id')  # Default sort by newest ID

            # Start with all maps
            maps = Map.objects.prefetch_related('categories').select_related(
                'continent', 'country', 'region'
            ).all()

            # Apply search
            if search_query:
                maps = maps.filter(
                    Q(title__icontains=search_query) |
                    Q(description__icontains=search_query) |
                    Q(categories__name__icontains=search_query)
                ).distinct()

            # Apply filters
            if category:
                maps = maps.filter(categories__code=category)
            if continent:
                maps = maps.filter(continent_id=continent)
            if country:
                maps = maps.filter(country_id=country)
            if region:
                maps = maps.filter(region_id=region)

            # Update sort options
            sort_options = {
                'title': 'title',
                '-title': '-title',
                'newest': '-id',
                'oldest': 'id'
            }
            
            # Apply sorting
            if sort_by in sort_options:
                maps = maps.order_by(sort_options[sort_by])

            # Pagination
            page = request.GET.get('page', 1)
            paginator = Paginator(maps, 9)  # Show 9 maps per page
            
            try:
                maps = paginator.page(page)
            except PageNotAnInteger:
                maps = paginator.page(1)
            except EmptyPage:
                maps = paginator.page(paginator.num_pages)

            # Get categories with counts
            categories = Category.objects.annotate(
                map_count=Count('mapcategory')
            ).order_by('-map_count')

            context = {
                'maps': maps,
                'categories': categories,
                'continents': Continent.objects.all(),
                'countries': Country.objects.all(),
                'regions': Region.objects.all(),
                'search_query': search_query,
                'selected_category': category,
                'selected_continent': continent,
                'selected_country': country,
                'selected_region': region,
                'sort_by': sort_by,
                'sort_options': sort_options,
            }

            return render(request, 'rootApp/maps.html', context)
