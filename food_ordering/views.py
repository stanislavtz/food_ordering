from django.views.generic import ListView, DetailView
from .models import FoodItem, MEAL_CATEGORIES


class MenuList(ListView):
    queryset = FoodItem.objects.all().order_by('-created_at')
    template_name = 'index.html'

    def get_context_data(self, **kwargs):
        context = {
            'menu': self.queryset,
            'categories': (meal[0] for meal in MEAL_CATEGORIES),
        }

        return context


class ItemDetails(DetailView):
    model = FoodItem
    template_name = 'menu_item_details.html'
    context_object_name = 'item'
