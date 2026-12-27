from django.shortcuts import render
from django.http import HttpResponse

from wmsapps.warehouses.models import SearchForm

# Create your views here.
def search_form(request):
  if request.method == 'POST':
    form = SearchForm(request.POST)
    if form.is_valid():
      cd = form.cleaned_data
      send_subject(
        cd['subject']
      )
      return HttpResponseRedirect('/')
    else:
      form = SearchForm(
        initial = {'subject': 'What should I help?'}
      )
    return render(request, 'search.html', {'form': form})