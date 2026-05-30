from fastapi import FastAPI, HTTPException, Query
from fastapi.middleware.cors import CORSMiddleware
from typing import Optional
from .schemas import HealthResponse, StatsResponse, ChartsResponse, TransactionResponse
from .data_service import data_service

app = FastAPI(title="Online Retail Sales Analysis API")

# Add CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.get("/health", response_model=HealthResponse)
async def health_check():
    """Health check endpoint."""
    return HealthResponse(
        status="healthy",
        message="Online Retail Sales Analysis API is running"
    )


@app.get("/stats", response_model=StatsResponse)
async def get_stats():
    """Get overall statistics."""
    try:
        stats = data_service.get_stats()
        return StatsResponse(**stats)
    except FileNotFoundError as e:
        raise HTTPException(status_code=404, detail=str(e))
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error retrieving stats: {str(e)}")


@app.get("/charts", response_model=ChartsResponse)
async def get_charts():
    """Get chart data for visualizations."""
    try:
        charts = data_service.get_charts()
        return ChartsResponse(**charts)
    except FileNotFoundError as e:
        raise HTTPException(status_code=404, detail=str(e))
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error retrieving charts: {str(e)}")


@app.get("/transactions", response_model=TransactionResponse)
async def get_transactions(
    country: Optional[str] = Query(None, description="Filter by country"),
    month: Optional[int] = Query(None, description="Filter by month (1-12)"),
    product: Optional[str] = Query(None, description="Filter by product name (partial match)"),
    customer_type: Optional[str] = Query(None, description="Filter by customer type"),
    limit: int = Query(100, description="Maximum number of transactions to return")
):
    """Get transactions with optional filters."""
    try:
        # Validate customer_type if provided
        if customer_type and customer_type not in ["Known Customer", "Unknown Customer"]:
            raise HTTPException(
                status_code=400, 
                detail="customer_type must be 'Known Customer' or 'Unknown Customer'"
            )
        
        transactions = data_service.get_transactions(
            country=country,
            month=month,
            product=product,
            customer_type=customer_type,
            limit=limit
        )
        return TransactionResponse(**transactions)
    except FileNotFoundError as e:
        raise HTTPException(status_code=404, detail=str(e))
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error retrieving transactions: {str(e)}")


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8003)
