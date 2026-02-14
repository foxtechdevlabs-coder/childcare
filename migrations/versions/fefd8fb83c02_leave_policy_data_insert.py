"""leave policy data insert

Revision ID: fefd8fb83c02
Revises: 61f91b41ab09
Create Date: 2025-10-03 10:26:35.401303

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa
from sqlalchemy.sql import table, column
from datetime import datetime


# revision identifiers, used by Alembic.
revision: str = 'fefd8fb83c02'
down_revision: Union[str, None] = '61f91b41ab09'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    # Define a lightweight table reference for bulk insert
    leave_policy_table = table(
        'leave_policy',
        column('id', sa.Integer),
        column('state_name', sa.String),
        column('leave_type', sa.String),
        column('granted', sa.Integer),
        column('created_at', sa.DateTime),
        column('updated_at', sa.DateTime),
    )

    now = datetime.now()

    op.bulk_insert(leave_policy_table, [
        {"id": 10, "state_name": "ANDAMAN AND NICOBAR ISLANDS", "leave_type": "Sick Leave", "granted": 10, "created_at": now, "updated_at": now},
        {"id": 11, "state_name": "ANDAMAN AND NICOBAR ISLANDS", "leave_type": "Casual Leave", "granted": 10, "created_at": now, "updated_at": now},
        {"id": 12, "state_name": "ANDAMAN AND NICOBAR ISLANDS", "leave_type": "Earned Leave", "granted": 10, "created_at": now, "updated_at": now},

        {"id": 13, "state_name": "ANDHRA PRADESH", "leave_type": "Sick Leave", "granted": 10, "created_at": now, "updated_at": now},
        {"id": 14, "state_name": "ANDHRA PRADESH", "leave_type": "Casual Leave", "granted": 10, "created_at": now, "updated_at": now},
        {"id": 15, "state_name": "ANDHRA PRADESH", "leave_type": "Earned Leave", "granted": 10, "created_at": now, "updated_at": now},

        {"id": 16, "state_name": "ARUNACHAL PRADESH", "leave_type": "Sick Leave", "granted": 10, "created_at": now, "updated_at": now},
        {"id": 17, "state_name": "ARUNACHAL PRADESH", "leave_type": "Casual Leave", "granted": 10, "created_at": now, "updated_at": now},
        {"id": 18, "state_name": "ARUNACHAL PRADESH", "leave_type": "Earned Leave", "granted": 10, "created_at": now, "updated_at": now},

        {"id": 19, "state_name": "ASSAM", "leave_type": "Sick Leave", "granted": 10, "created_at": now, "updated_at": now},
        {"id": 20, "state_name": "ASSAM", "leave_type": "Casual Leave", "granted": 10, "created_at": now, "updated_at": now},
        {"id": 21, "state_name": "ASSAM", "leave_type": "Earned Leave", "granted": 10, "created_at": now, "updated_at": now},

        {"id": 22, "state_name": "BIHAR", "leave_type": "Sick Leave", "granted": 10, "created_at": now, "updated_at": now},
        {"id": 23, "state_name": "BIHAR", "leave_type": "Casual Leave", "granted": 10, "created_at": now, "updated_at": now},
        {"id": 24, "state_name": "BIHAR", "leave_type": "Earned Leave", "granted": 10, "created_at": now, "updated_at": now},

        {"id": 25, "state_name": "CHANDIGARH", "leave_type": "Sick Leave", "granted": 10, "created_at": now, "updated_at": now},
        {"id": 26, "state_name": "CHANDIGARH", "leave_type": "Casual Leave", "granted": 10, "created_at": now, "updated_at": now},
        {"id": 27, "state_name": "CHANDIGARH", "leave_type": "Earned Leave", "granted": 10, "created_at": now, "updated_at": now},

        {"id": 28, "state_name": "CHHATTISGARH", "leave_type": "Sick Leave", "granted": 10, "created_at": now, "updated_at": now},
        {"id": 29, "state_name": "CHHATTISGARH", "leave_type": "Casual Leave", "granted": 10, "created_at": now, "updated_at": now},
        {"id": 30, "state_name": "CHHATTISGARH", "leave_type": "Earned Leave", "granted": 10, "created_at": now, "updated_at": now},

        {"id": 31, "state_name": "DADRA AND NAGAR HAVELI AND DAMAN AND DIU", "leave_type": "Sick Leave", "granted": 10, "created_at": now, "updated_at": now},
        {"id": 32, "state_name": "DADRA AND NAGAR HAVELI AND DAMAN AND DIU", "leave_type": "Casual Leave", "granted": 10, "created_at": now, "updated_at": now},
        {"id": 33, "state_name": "DADRA AND NAGAR HAVELI AND DAMAN AND DIU", "leave_type": "Earned Leave", "granted": 10, "created_at": now, "updated_at": now},

        {"id": 34, "state_name": "DELHI", "leave_type": "Sick Leave", "granted": 10, "created_at": now, "updated_at": now},
        {"id": 35, "state_name": "DELHI", "leave_type": "Casual Leave", "granted": 10, "created_at": now, "updated_at": now},
        {"id": 36, "state_name": "DELHI", "leave_type": "Earned Leave", "granted": 10, "created_at": now, "updated_at": now},

        {"id": 37, "state_name": "GOA", "leave_type": "Sick Leave", "granted": 10, "created_at": now, "updated_at": now},
        {"id": 38, "state_name": "GOA", "leave_type": "Casual Leave", "granted": 10, "created_at": now, "updated_at": now},
        {"id": 39, "state_name": "GOA", "leave_type": "Earned Leave", "granted": 10, "created_at": now, "updated_at": now},

        {"id": 40, "state_name": "GUJARAT", "leave_type": "Sick Leave", "granted": 10, "created_at": now, "updated_at": now},
        {"id": 41, "state_name": "GUJARAT", "leave_type": "Casual Leave", "granted": 10, "created_at": now, "updated_at": now},
        {"id": 42, "state_name": "GUJARAT", "leave_type": "Earned Leave", "granted": 10, "created_at": now, "updated_at": now},

        {"id": 43, "state_name": "HARYANA", "leave_type": "Sick Leave", "granted": 10, "created_at": now, "updated_at": now},
        {"id": 44, "state_name": "HARYANA", "leave_type": "Casual Leave", "granted": 10, "created_at": now, "updated_at": now},
        {"id": 45, "state_name": "HARYANA", "leave_type": "Earned Leave", "granted": 10, "created_at": now, "updated_at": now},

        {"id": 46, "state_name": "HIMACHAL PRADESH", "leave_type": "Sick Leave", "granted": 10, "created_at": now, "updated_at": now},
        {"id": 47, "state_name": "HIMACHAL PRADESH", "leave_type": "Casual Leave", "granted": 10, "created_at": now, "updated_at": now},
        {"id": 48, "state_name": "HIMACHAL PRADESH", "leave_type": "Earned Leave", "granted": 10, "created_at": now, "updated_at": now},

        {"id": 49, "state_name": "JAMMU AND KASHMIR", "leave_type": "Sick Leave", "granted": 10, "created_at": now, "updated_at": now},
        {"id": 50, "state_name": "JAMMU AND KASHMIR", "leave_type": "Casual Leave", "granted": 10, "created_at": now, "updated_at": now},
        {"id": 51, "state_name": "JAMMU AND KASHMIR", "leave_type": "Earned Leave", "granted": 10, "created_at": now, "updated_at": now},

        {"id": 52, "state_name": "JHARKHAND", "leave_type": "Sick Leave", "granted": 10, "created_at": now, "updated_at": now},
        {"id": 53, "state_name": "JHARKHAND", "leave_type": "Casual Leave", "granted": 10, "created_at": now, "updated_at": now},
        {"id": 54, "state_name": "JHARKHAND", "leave_type": "Earned Leave", "granted": 10, "created_at": now, "updated_at": now},

        {"id": 55, "state_name": "KARNATAKA", "leave_type": "Sick Leave", "granted": 10, "created_at": now, "updated_at": now},
        {"id": 56, "state_name": "KARNATAKA", "leave_type": "Casual Leave", "granted": 10, "created_at": now, "updated_at": now},
        {"id": 57, "state_name": "KARNATAKA", "leave_type": "Earned Leave", "granted": 10, "created_at": now, "updated_at": now},

        {"id": 58, "state_name": "KERALA", "leave_type": "Sick Leave", "granted": 10, "created_at": now, "updated_at": now},
        {"id": 59, "state_name": "KERALA", "leave_type": "Casual Leave", "granted": 10, "created_at": now, "updated_at": now},
        {"id": 60, "state_name": "KERALA", "leave_type": "Earned Leave", "granted": 10, "created_at": now, "updated_at": now},

        {"id": 61, "state_name": "LADAKH", "leave_type": "Sick Leave", "granted": 10, "created_at": now, "updated_at": now},
        {"id": 62, "state_name": "LADAKH", "leave_type": "Casual Leave", "granted": 10, "created_at": now, "updated_at": now},
        {"id": 63, "state_name": "LADAKH", "leave_type": "Earned Leave", "granted": 10, "created_at": now, "updated_at": now},

        {"id": 64, "state_name": "LAKSHADWEEP", "leave_type": "Sick Leave", "granted": 10, "created_at": now, "updated_at": now},
        {"id": 65, "state_name": "LAKSHADWEEP", "leave_type": "Casual Leave", "granted": 10, "created_at": now, "updated_at": now},
        {"id": 66, "state_name": "LAKSHADWEEP", "leave_type": "Earned Leave", "granted": 10, "created_at": now, "updated_at": now},

        {"id": 67, "state_name": "MADHYA PRADESH", "leave_type": "Sick Leave", "granted": 10, "created_at": now, "updated_at": now},
        {"id": 68, "state_name": "MADHYA PRADESH", "leave_type": "Casual Leave", "granted": 10, "created_at": now, "updated_at": now},
        {"id": 69, "state_name": "MADHYA PRADESH", "leave_type": "Earned Leave", "granted": 10, "created_at": now, "updated_at": now},

        {"id": 70, "state_name": "MANIPUR", "leave_type": "Sick Leave", "granted": 10, "created_at": now, "updated_at": now},
        {"id": 71, "state_name": "MANIPUR", "leave_type": "Casual Leave", "granted": 10, "created_at": now, "updated_at": now},
        {"id": 72, "state_name": "MANIPUR", "leave_type": "Earned Leave", "granted": 10, "created_at": now, "updated_at": now},

        {"id": 73, "state_name": "MEGHALAYA", "leave_type": "Sick Leave", "granted": 10, "created_at": now, "updated_at": now},
        {"id": 74, "state_name": "MEGHALAYA", "leave_type": "Casual Leave", "granted": 10, "created_at": now, "updated_at": now},
        {"id": 75, "state_name": "MEGHALAYA", "leave_type": "Earned Leave", "granted": 10, "created_at": now, "updated_at": now},

        {"id": 76, "state_name": "MIZORAM", "leave_type": "Sick Leave", "granted": 10, "created_at": now, "updated_at": now},
        {"id": 77, "state_name": "MIZORAM", "leave_type": "Casual Leave", "granted": 10, "created_at": now, "updated_at": now},
        {"id": 78, "state_name": "MIZORAM", "leave_type": "Earned Leave", "granted": 10, "created_at": now, "updated_at": now},

        {"id": 79, "state_name": "NAGALAND", "leave_type": "Sick Leave", "granted": 10, "created_at": now, "updated_at": now},
        {"id": 80, "state_name": "NAGALAND", "leave_type": "Casual Leave", "granted": 10, "created_at": now, "updated_at": now},
        {"id": 81, "state_name": "NAGALAND", "leave_type": "Earned Leave", "granted": 10, "created_at": now, "updated_at": now},

        {"id": 82, "state_name": "ODISHA", "leave_type": "Sick Leave", "granted": 10, "created_at": now, "updated_at": now},
        {"id": 83, "state_name": "ODISHA", "leave_type": "Casual Leave", "granted": 10, "created_at": now, "updated_at": now},
        {"id": 84, "state_name": "ODISHA", "leave_type": "Earned Leave", "granted": 10, "created_at": now, "updated_at": now},

        {"id": 85, "state_name": "PUDUCHERRY", "leave_type": "Sick Leave", "granted": 10, "created_at": now, "updated_at": now},
        {"id": 86, "state_name": "PUDUCHERRY", "leave_type": "Casual Leave", "granted": 10, "created_at": now, "updated_at": now},
        {"id": 87, "state_name": "PUDUCHERRY", "leave_type": "Earned Leave", "granted": 10, "created_at": now, "updated_at": now},

        {"id": 88, "state_name": "PUNJAB", "leave_type": "Sick Leave", "granted": 10, "created_at": now, "updated_at": now},
        {"id": 89, "state_name": "PUNJAB", "leave_type": "Casual Leave", "granted": 10, "created_at": now, "updated_at": now},
        {"id": 90, "state_name": "PUNJAB", "leave_type": "Earned Leave", "granted": 10, "created_at": now, "updated_at": now},

        {"id": 91, "state_name": "RAJASTHAN", "leave_type": "Sick Leave", "granted": 10, "created_at": now, "updated_at": now},
        {"id": 92, "state_name": "RAJASTHAN", "leave_type": "Casual Leave", "granted": 10, "created_at": now, "updated_at": now},
        {"id": 93, "state_name": "RAJASTHAN", "leave_type": "Earned Leave", "granted": 10, "created_at": now, "updated_at": now},

        {"id": 94, "state_name": "SIKKIM", "leave_type": "Sick Leave", "granted": 10, "created_at": now, "updated_at": now},
        {"id": 95, "state_name": "SIKKIM", "leave_type": "Casual Leave", "granted": 10, "created_at": now, "updated_at": now},
        {"id": 96, "state_name": "SIKKIM", "leave_type": "Earned Leave", "granted": 10, "created_at": now, "updated_at": now},

        {"id": 97, "state_name": "TRIPURA", "leave_type": "Sick Leave", "granted": 10, "created_at": now, "updated_at": now},
        {"id": 98, "state_name": "TRIPURA", "leave_type": "Casual Leave", "granted": 10, "created_at": now, "updated_at": now},
        {"id": 99, "state_name": "TRIPURA", "leave_type": "Earned Leave", "granted": 10, "created_at": now, "updated_at": now},

        {"id": 100, "state_name": "UTTAR PRADESH", "leave_type": "Sick Leave", "granted": 10, "created_at": now, "updated_at": now},
        {"id": 101, "state_name": "UTTAR PRADESH", "leave_type": "Casual Leave", "granted": 10, "created_at": now, "updated_at": now},
        {"id": 102, "state_name": "UTTAR PRADESH", "leave_type": "Earned Leave", "granted": 10, "created_at": now, "updated_at": now},

        {"id": 103, "state_name": "UTTARAKHAND", "leave_type": "Sick Leave", "granted": 10, "created_at": now, "updated_at": now},
        {"id": 104, "state_name": "UTTARAKHAND", "leave_type": "Casual Leave", "granted": 10, "created_at": now, "updated_at": now},
        {"id": 105, "state_name": "UTTARAKHAND", "leave_type": "Earned Leave", "granted": 10, "created_at": now, "updated_at": now},

        {"id": 106, "state_name": "WEST BENGAL", "leave_type": "Sick Leave", "granted": 10, "created_at": now, "updated_at": now},
        {"id": 107, "state_name": "WEST BENGAL", "leave_type": "Casual Leave", "granted": 10, "created_at": now, "updated_at": now},
        {"id": 108, "state_name": "WEST BENGAL", "leave_type": "Earned Leave", "granted": 10, "created_at": now, "updated_at": now},
    ])


def downgrade() -> None:
    # ### commands auto generated by Alembic - please adjust! ###
    pass
    # ### end Alembic commands ###
