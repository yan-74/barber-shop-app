from flask import render_template, abort, flash, redirect, url_for
from .forms import *
from models.database import db
from models.data_classes import Product
from app.products import products_bp

@products_bp.route('/products', methods=['GET', 'POST'])
def list_products():
    products = db.get_products()
    return render_template('products.html', products=products)

@products_bp.route('/product/<int:product_id>', methods=['GET'])
def product_detail(product_id):
    product = db.get_product_by_id(product_id)
    if product != None:
        return render_template('./product.html', product=product)
    else:
        flash("Product not found.", "error")
        return redirect(url_for('product.list_products'))