from django.contrib.auth.mixins import LoginRequiredMixin, UserPassesTestMixin
from django.views.generic import ListView, DetailView, CreateView, UpdateView, DeleteView
from django.urls import reverse_lazy
from .models import Employee

class EmployeeListView(LoginRequiredMixin, ListView):
    model = Employee
    template_name = 'directory/employee_list.html'
    context_object_name = 'employees'
    paginate_by = 5

    def get_queryset(self):
        queryset = super().get_queryset()
        department = self.request.GET.get('department', '')
        if department:
            queryset = queryset.filter(department=department)
        return queryset

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['departments'] = Employee.DEPARTMENT_CHOICES
        context['selected_department'] = self.request.GET.get('department', '')
        return context

class EmployeeDetailView(LoginRequiredMixin, DetailView):
    model = Employee
    template_name = 'directory/employee_detail.html'
    context_object_name = 'employee'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        # Breadcrumb: Home > Department > Employee Name
        context['breadcrumb'] = [
            {'name': 'Home', 'url': reverse_lazy('employee-list')},
            {'name': self.object.department, 'url': f"?department={self.object.department}"},
            {'name': self.object.name, 'url': ''},
        ]
        return context

class HRRequiredMixin(UserPassesTestMixin, LoginRequiredMixin):
    def test_func(self):
        return self.request.user.is_staff

class EmployeeCreateView(HRRequiredMixin, CreateView):
    model = Employee
    fields = ['name', 'department', 'position', 'email', 'phone', 'address']
    template_name = 'directory/employee_form.html'
    success_url = reverse_lazy('employee-list')

class EmployeeUpdateView(HRRequiredMixin, UpdateView):
    model = Employee
    fields = ['name', 'department', 'position', 'email', 'phone', 'address']
    template_name = 'directory/employee_form.html'
    success_url = reverse_lazy('employee-list')

class EmployeeDeleteView(HRRequiredMixin, DeleteView):
    model = Employee
    template_name = 'directory/employee_confirm_delete.html'
    success_url = reverse_lazy('employee-list')
