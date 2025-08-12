from django.shortcuts import redirect, reverse
from django.contrib.auth.decorators import login_required
from django.contrib.auth import get_user_model
from functools import wraps

User = get_user_model()


def user_permission (function):
  @login_required(login_url='root_app:login')
  @wraps(function)
  def wrap(request, *args, **kwargs):
    # Check if user is authenticated:
    if request.user.is_authenticated:
      user_obj = User.objects.filter(username = request.user).first()
      
      if user_obj:
        user_data = {'data': user_obj}
        return function(request, user_data, **kwargs)
    else:
      return redirect('root_app:login')
    
  return wrap