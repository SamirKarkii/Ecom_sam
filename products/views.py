from django.shortcuts import render, get_object_or_404
from django.db.models import Q 
from .models import Product

def product_list(request):
    """
    Handles Search and Category Filtering for the Home Page.
    """
    query = request.GET.get('q')
    category_filter = request.GET.get('category')
    
    products = Product.objects.all()

    if query:
        products = products.filter(
            Q(name__icontains=query) | Q(description__icontains=query)
        )
    
    if category_filter and category_filter != 'all':
        products = products.filter(category=category_filter)

    categories = ['Keyboard', 'Mouse', 'Monitor', 'GPU', 'RAM']

    return render(request, 'products/index.html', {
        'products': products,
        'categories': categories,
        'selected_category': category_filter
    })

def product_detail(request, pk):
    """
    ALGORITHM: Content-Based Recommendation using Keyword Overlap & Weighted Scoring.
    """
    product = get_object_or_404(Product, pk=pk)
    
    # 1. Get all other products to compare against
    candidate_products = Product.objects.exclude(id=pk)
    
    # 2. Tokenize the content of the current product (Name + Description)
    current_features = set((product.name + " " + product.description).lower().split())
    
    scored_products = []

    for candidate in candidate_products:
        # 3. Tokenize candidate features
        candidate_features = set((candidate.name + " " + candidate.description).lower().split())
        
        # 4. Calculate Similarity Score (Word Intersection)
        # This checks how many unique keywords both products share
        common_words = current_features.intersection(candidate_features)
        similarity_score = len(common_words)
        
        # 5. Apply Category Boost (Weighting)
        # If the items are in the same category, we give them a higher relevance score
        if candidate.category == product.category:
            similarity_score += 20
            
        scored_products.append({
            'product': candidate,
            'score': similarity_score
        })

    # 6. Sort by highest score first and take the top 3
    scored_products.sort(key=lambda x: x['score'], reverse=True)
    related_products = [item['product'] for item in scored_products[:3]]
    
    context = {
        'product': product,
        'related_products': related_products,
    }
    return render(request, 'products/product_detail.html', context)