import React from 'react'
import { Card } from 'react-bootstrap'
import Rating from './Rating'
import { Link } from 'react-router-dom'

function ComProduct({product}) {
  return (
    <div>

      <Card className="p-3 my-3 rounded">

            <Link to={`/product/${product._id}`}> 
                <Card.Img src={product.image} className='card-img-top'/>
            </Link>

            <Card.Body>
              <Link to={`/product/${product._id}`} >  
                <Card.Title as="h5">
                  <strong>{product.name}</strong>
                </Card.Title>
              </Link>

              <Card.Text as="div" className='my-3'>
                  <Rating 
                  value={product.rating} 
                  text={`${product.numReviews} reviews`} 
                  color='#f8e825'  // <-- این خط را اضافه کنید
                />
              </Card.Text>

              <Card.Text as="h5">
                ${product.price}
              </Card.Text>

            </Card.Body>
        </Card>
    </div>
  )
}

export default ComProduct
