from rest_framework import serializers
from .models import MultipleChoiceQuestion, MultipleChoiceOption

class QuestionSerializer(serializers.Serializer):
    question_text = serializers.CharField() # This serializer expects a question_text char field
    pub_date = serializers.DateTimeField()  # This serializer expects a pub_date date time field

    def create(self, validated_data):
        """
        Create and return a new `MultipleChoiceQuestion` instance, given the validated data
        """
        return MultipleChoiceQuestion.objects.create(**validated_data)

    def update(self, instance, validated_data):
        """
        Update and return an existing `MultipleChoiceQuestion` instance, given the validated data
        """
        instance.question_text = validated_data.get('question_text', instance.question_text)
        instance.pub_date = validated_data.get('pub_date', instance.pub_date)
        instance.save()
        return instance

# With help from https://www.django-rest-framework.org/api-guide/serializers/ by Django REST framework, Downloaded 2024-09-30
# Class from Microsoft, Copilot, "How can I check that each question and answer in the list of answers is between 1 and 200 characters long?", 2024-09-29
class AddQuestionSerializer(serializers.Serializer):
    # Fails if the question or answers field is empty, longer than 200 characters, or shorter than 1 character
    # The serializer expects a question field and an answers field
    question = serializers.CharField(min_length=1, max_length=200) 
    answers = serializers.ListField(
        child=serializers.CharField(min_length=1, max_length=200),
        min_length=1
    )
    
    def create(self, validated_data):
        """
        Create and return a new `MultipleChoiceQuestion` instance, given the validated data
        Create a new `MultipleChoiceOption` instance for each answer in the validated data
        Function is needed to create a serializer in the views.py file
        Need to check if created serializer is valid in add_question function in views.py
        This function is called when we call serializer.save() in the add_question function in views.py
        """
        question_text = validated_data['question']
        answers = validated_data['answers']
        question = MultipleChoiceQuestion.objects.create(question_text=question_text)
        # Must create a new MultipleChoiceOption for each answer in the list of answers
        # Each multiple choice option belongs to a multiple choice question, as outline in the models.py file
        for answer in answers:
            MultipleChoiceOption.objects.create(question=question, choice_text=answer)
        return question
    
    # With help from https://www.django-rest-framework.org/api-guide/serializers/#advanced-serializer-usage, by Django REST framework, Downloaded 2024-09-30
    
    # Function from Microsoft, Copilot, "Help fix this error: "AttributeError: Got AttributeError when attempting to 
    # get a value for field question on serializer AddQuestionSerializer. The serializer field might be named incorrectly 
    # and not match any attribute or key on the MultipleChoiceQuestion instance.", 2024-09-30
    def to_representation(self, instance):
        """
        Returns the instance in a dictionary format
        Needed to ensure the output matches the expected API post payload as per the requirements
        """
        # Defines how the data is represented when the serializer is called
        # Instance is the MultipleChoiceQuestion object that is being serialized
        # create method needs to use question_text instead of question since the attribute in the model is question_text
        return {
            'question': instance.question_text, # Retrieves question_text field from the instance and assigns it the key 'question'
            'answers': [answer.choice_text for answer in instance.multiplechoiceoption_set.all()]
            # Retrieves all MultipleChoiceOption objects that belong to the instance and creates a list of their choice_text fields
        }