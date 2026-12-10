from decimal import Decimal
from uuid import UUID

from sqlalchemy import extract, func, select

from app.core.dependencies import Session
from app.models import Category, Transaction
from app.models.category import CategoryType


class ReportRepository:
    def __init__(
        self,
        db:Session
    ):
        self.db =db
    def get_total_income(
        self,
        user_id: UUID,
        year: int | None = None,
        month: int | None = None,
    ) ->Decimal:
        
        stmt =(
            select(
                func.coalesce(
                    func.sum(Transaction.amount),
                    0,
                )
            )
            .join(Category)
            .where(
                Transaction.user_id == user_id,
                Category.type == CategoryType.INCOME, 
            )
        )
        if year is not None:
            stmt = stmt.where(
            extract(
                "year",
                Transaction.transaction_date,
                )
                == year
            )
        if month is not None:
            stmt =stmt.where(
                extract(
                    "month",
                    Transaction.transaction_date
                )
                == month
            )
        return self.db.scalar(stmt)
    
    
    
    
    def get_total_expense(
    self,
    user_id: UUID,
    year: int | None = None,
    month: int | None = None,
    ) -> Decimal:
        stmt = (
            select(
                func.coalesce(
                    func.sum(Transaction.amount),
                    0,
                )
            )
            .join(Category)
            .where(
                Transaction.user_id == user_id,
                Category.type == CategoryType.EXPENSE,
            )
        )
        if year is not None:
            stmt = stmt.where(
            extract(
                "year",
                Transaction.transaction_date,
                )
                == year
            )
        if month is not None:
            stmt = stmt.where(
            extract(
                "month",
                Transaction.transaction_date,
                )
                == month
            )
        return self.db.scalar(stmt)
    
    
    
    
    
    
    
    
    

    


