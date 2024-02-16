from django.shortcuts import get_object_or_404, render
from django.http import HttpResponse, HttpResponseRedirect, Http404
from django.urls import reverse
from django.views import generic
from django.utils import timezone

from .models import Question, Choice, Report
from .forms import ReportForm

class IndexView(generic.ListView):
    template_name = "polls/index.html"
    context_object_name = "latest_question_list"

    def get_queryset(self):
        """Return the last five published questions."""
        return Question.objects.filter(pub_date__lte=timezone.now()).order_by("-pub_date")[:5]


def detail(request, question_id):
    question = get_object_or_404(Question, pk=question_id)
    latest_question_list = Question.objects.filter(pub_date__lte=timezone.now()).order_by("-pub_date")[:5]
    return render(request, "polls/detail.html", {"question": question, "latest_question_list": latest_question_list})


def result(request, question_id):
    question = get_object_or_404(Question, pk=question_id)
    latest_question_list = Question.objects.filter(pub_date__lte=timezone.now()).order_by("-pub_date")[:5]
    return render(request, "polls/results.html", {"question": question, "latest_question_list": latest_question_list})

def vote(request, question_id):
    question = get_object_or_404(Question, pk=question_id)
    try:
        selected_choice = question.choice_set.get(pk=request.POST["choice"])
    except (KeyError, Choice.DoesNotExist):
        # Redisplay the question voting form.
        return render(
            request,
            "polls/detail.html",
            {
                "question": question,
                "error_message": "You didn't select a choice.",
            },
        )
    else:
        selected_choice.votes += 1
        selected_choice.save()
        # Always return an HttpResponseRedirect after successfully dealing
        # with POST data. This prevents data from being posted twice if a
        # user hits the Back button.
        return HttpResponseRedirect(reverse("polls:results", args=(question.id,)))  


def report(request, question_id):
    question = get_object_or_404(Question, pk=question_id)
    latest_question_list = Question.objects.filter(pub_date__lte=timezone.now()).order_by("-pub_date")[:5]
    if request.method == "POST":
        # create a form instance and populate it with data from the request:
        form = ReportForm(request.POST)
        # check whether it's valid:
        if form.is_valid():
            # process the data in form.cleaned_data as required
            # ...
            # redirect to a new URL:
            return HttpResponseRedirect("/reportsubmit/")

    # if a GET (or any other method) we'll create a blank form
    else:
        form = ReportForm()

    return render(request, "polls/report.html", {"form": form, "question": question, "latest_question_list": latest_question_list})


def report_submit(request, question_id):
    question = get_object_or_404(Question, pk=question_id)
    question.report_set.create(username=request.POST["username"], problem=request.POST["problem"])
    return HttpResponseRedirect(reverse("polls:reportsubmitconfirm", args=(question.id,)))


class ReportSubmitConfirmView(generic.DetailView):
    model = Question
    template_name = "polls/reportsubmitconfirm.html"
