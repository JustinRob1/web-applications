from django.http import HttpResponseRedirect
from django.shortcuts import get_object_or_404, render
from django.urls import reverse
from django.views import generic
from .models import MultipleChoiceQuestion, MultipleChoiceOption, Comment
from rest_framework.decorators import api_view
from rest_framework.response import Response
from .serializers import QuestionSerializer, AddQuestionSerializer

class IndexView(generic.ListView):
    template_name = "polls/index.html"
    context_object_name = "latest_question_list"

    def get_queryset(self):
        """Return the last five published questions."""
        return MultipleChoiceQuestion.objects.order_by("-pub_date")[:5]

class DetailView(generic.DetailView):
    model = MultipleChoiceQuestion
    context_object_name = "question"
    template_name = "polls/detail.html"

class ResultsView(generic.DetailView):
    model = MultipleChoiceQuestion
    context_object_name = "question"
    template_name = "polls/results.html"

def vote(request, question_id):
    question = get_object_or_404(MultipleChoiceQuestion, pk=question_id)
    try:
        selected_choice = question.multiplechoiceoption_set.get(pk=request.POST["choice"])
    except (KeyError, MultipleChoiceOption.DoesNotExist):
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
    
@api_view(['GET'])
def get_questions(request):
    """
    Get the list of questions on our website
    """
    questions = MultipleChoiceQuestion.objects.all()
    serializer = QuestionSerializer(questions, many=True)   # many=True specifies that the input is not just a single question
    return Response(serializer.data)

@api_view(['POST'])
def update_question(request, pk):
    """
    Update a specific question
    """
    question = MultipleChoiceQuestion.objects.get(id=pk)
    serializer = QuestionSerializer(question, data=request.data, partial=True)  # partial=True means that not all required serializer properties are needed/given to the serializer.
    if serializer.is_valid():
        serializer.save()
        return Response(serializer.data)
    return Response(status=400, data=serializer.errors)

# With help from https://www.django-rest-framework.org/api-guide/serializers/ by Django REST framework, Downlaoded 2024-09-30
# With help from https://github.com/UAlberta-CMPUT401-Wi2024/api-assignment-JustinRob1 by Justin Robertson, 2024-09-29
# With help from https://github.com/uofa-cmput404/f24-d01-d02-labsignment-django-JustinRob1 by Justin Robertson, 2024-09-29
@api_view(['POST'])
def add_question(request):
    """
    Add a new question with multiple choice options
    """
    # Must return a 405 code if the request method is not POST, as per the requirements
    if request.method == 'POST':
        serializer = AddQuestionSerializer(data=request.data)
        # Must throw a 400 if the question or answer is not valid
        # Both fields must be provided in the post payload
        # Serializer will not be valid if the data is not valid
        if serializer.is_valid():
            serializer.save()
            return Response(status=201, data=serializer.data)
        return Response(status=400, data=serializer.errors)
    else: 
        return Response(status=405)

# With help from https://www.django-rest-framework.org/api-guide/serializers/ by Django REST framework, Downlaoded 2024-09-30
# With help from https://github.com/UAlberta-CMPUT401-Wi2024/api-assignment-JustinRob1 by Justin Robertson, 2024-09-29
# With help from https://github.com/uofa-cmput404/f24-d01-d02-labsignment-django-JustinRob1 by Justin Robertson, 2024-09-29
def add_comment(request, question_id):
    """
    Add a comment to a specific question
    """
    question = get_object_or_404(MultipleChoiceQuestion, pk=question_id)
    # Must return a 404 code if the question id provided is invalid, as per the requirements
    if not question:
        return Response(status=404)
    
    # Must return a 405 code if the request method is not POST, as per the requirements
    if request.method == 'POST':
        username = request.POST['username']
        content = request.POST['content']
        # Request must not be created if the username or content is empty
        if username and content:
            comment = Comment(username=username, content=content, question=question)
            comment.save()
        # Need to redirect back to the poll results page regardless of whether the request was valid or not
        # With help from vote function above
        return HttpResponseRedirect(reverse("polls:results", args=(question.id,)))  
    else: 
        return Response(status=405)