from flask import render_template, abort, flash, redirect, url_for
from .forms import *
from models.database import db
from models.data_classes import Product
from app.products import products_bp
from .forms import ProductForm, EditProductForm

@products_bp.route('/products', methods=['GET', 'POST'])
def list_products():
    products = db.get_products()
    return render_template('products.html', products=products)

    
@products_bp.route('/add_product', methods=['GET', 'POST'])
def add_product():
    form = ProductForm()
    if form.validate_on_submit():
        new_product = Product(
            None,
            form.product_name.data, 
            form.product_price.data, 
            form.product_description.data,
            form.product_quantity.data
        )
        db.add_product(new_product)
        flash(f'Product successfully created!', 'success')
        return redirect(url_for('product.list_products'))
    return render_template('./add_product.html', form=form)

@products_bp.route('/delete_product/<int:product_id>', methods=['GET', 'POST'])
def delete_product(product_id):
    db.delete_product(product_id)
    return redirect(url_for('product.list_products'))

@products_bp.route('/product/<int:product_id>', methods=['GET', 'POST'])
def edit_product(product_id):
    product = db.get_product_by_id(product_id)
    if not product:
        flash("Product not found.", "error")
        return redirect(url_for('product.list_products'))  # or appropriate name

    form = EditProductForm(obj=product)

    if form.validate_on_submit(): # either takes whats in the form or whats already set so that you can change only what you want and not have to type everything
        try:
            db.edit_product(
                form.product_name.data or product.name, 
                form.product_price.data if form.product_price.data is not None else product.price,  #Since ints and strings are different in how bools work, have to use if instead of or 
                form.product_description.data or product.description, 
                form.product_quantity.data if form.product_quantity.data is not None else product.quantity, 
                product_id
            )
            flash(f'Product successfully edited!', 'success')
            return redirect(url_for('product.list_products'))
        except Exception as e:
            flash(f"Error: {e}", 'danger')


    return render_template('./product.html', form=form, product=product)

@products_bp.route('/buy_now/<int:product_id>', methods=['GET', 'POST'])
def buy_now(product_id): #reduces quantity by one and redirects to buy screen 
    try:
        result = db.buy_product(product_id)
        if result == False:
            flash(f'No product in stock', 'danger')
            return redirect(url_for('product.list_products'))
        else:
            flash(f'Product successfully bought!', 'success')
    except Exception as e:
        flash(f"Error: {e}", 'danger')

    return render_template('./buy_screen.html')
