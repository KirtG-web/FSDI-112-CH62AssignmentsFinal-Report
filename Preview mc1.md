Mini Challenge 5 - Add the Update functionality

Create a new class on view.py called 'PostUpdateView' that inherits from the generic class UpdateView.

The 'PostUpdateView' class uses the same attributes as the Post CreateView (make sure to link the class to a new html file called edit.html)

The creation of the URL will require a number in the endpoint name (just like hte detaile view)

The edit.html file would look exactly as the new.html

In the detail.html you need to add in the href for the Edit button the url jinja tag to the PostUpdateView url.
