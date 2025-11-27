from django.shortcuts import render

from django.views.generic import TemplateView, ListView

from django.views.generic import CreateView

from django.urls import reverse_lazy

from .forms import ShopPostForm

from django.utils.decorators import method_decorator

from django.contrib.auth.decorators import login_required

from .models import ShopPost

from django.views.generic import DetailView

class IndexView(ListView):
    template_name = 'index.html'
    queryset = ShopPost.objects.order_by('-posted_at')
    paginate_by = 8
    
    
@method_decorator(login_required, name='dispatch')
class CreateShopView(CreateView):
    form_class = ShopPostForm
    template_name = 'post_shop.html'
    success_url = reverse_lazy('shop:post_done')
    def form_valid(self, form):
        postdata = form.save(commit=False)
        postdata.user = self.request.user
        postdata.save()
        return super().form_valid(form)
    
class PostSuccessView(TemplateView):
    template_name = 'post_success.html'
    
    
class CategoryView(ListView):
    template_name ='index.html'
    paginate_by = 8

    def get_queryset(self):
      category_id = self.kwargs['category']
      categories = ShopPost.objects.filter(
        category=category_id).order_by('-posted_at')
      return categories
  
class DetailView(DetailView):
  
  template_name ='detail.html'
  
  model = ShopPost