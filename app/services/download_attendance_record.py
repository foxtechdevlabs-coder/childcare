from io import BytesIO
import pandas as pd
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.utils import get_column_letter
from fastapi.exceptions import HTTPException
from fastapi.responses import StreamingResponse
from app.models.student_attendance_models import StudentAttendance
from app.models.centerhead_attendance_models import CenterHeadAttendance

def download_attendance_record(request,data,session):
    try:
        if request.role == 3:
            attendance = session.query(CenterHeadAttendance).filter(CenterHeadAttendance.center_head_id == request.id,
                                                                    CenterHeadAttendance.date >= request.start_date,
                                                                    CenterHeadAttendance.date <= request.end_date).all()
        elif request.role == 5:
            attendance = session.query(StudentAttendance).filter(StudentAttendance.student_id == request.id,
                                                                 StudentAttendance.date >= request.start_date,
                                                                 StudentAttendance.date <= request.end_date).all()
        else:
            raise HTTPException(status_code=404, detail="Access denied for this role")
        
        attendance_data = [{
                            'Date': att.date,
                            'Check In': 'Yes' if att.check_in_status else 'No',
                            'Check In Time': att.check_in_time.strftime('%H:%M:%S') if att.check_in_time else None,
                            'Check Out': 'Yes' if att.check_out_status else 'No',
                            'Check Out Time': att.check_out_time.strftime('%H:%M:%S') if att.check_out_time else None
                            }for att in attendance]
        
        df = pd.DataFrame(attendance_data)
        df.sort_values(by='Date', ascending=True, inplace=True)
        df = df.loc[:, (df != '-').any(axis=0)]
        output = BytesIO()
        with pd.ExcelWriter(output, engine='openpyxl') as writer:
                df.to_excel(writer, index=False, sheet_name='AttendanceRecord')
                
                # Access the workbook and worksheet
                worksheet = writer.sheets['AttendanceRecord']
                worksheet.row_dimensions[1].height = 20
                header_font = Font(bold=True, color="FFFFFF")
                header_fill = PatternFill(start_color="B0289B", end_color="B0289B", fill_type="solid")

                # Apply the style to the header
                for cell in worksheet[1]:
                    cell.font = header_font
                    cell.fill = header_fill
        
                for col in df.columns:
                    col_letter = get_column_letter(df.columns.get_loc(col) + 1)
                    worksheet.column_dimensions[col_letter].width = max(len(col), 20) + 2 
                
                # Apply left alignment & colour to all other cells
                left_alignment = Alignment(horizontal="left", wrap_text=True, indent=1)
                center_alignment = Alignment(horizontal="center", wrap_text=True)
                white_fill = PatternFill(start_color="FFFFFF", end_color="FFFFFF", fill_type="solid")
                pink_fill = PatternFill(start_color="FFF2FD", end_color="FFF2FD", fill_type="solid")
                thin_border = Border(left=Side(style='thin'),
                                    right=Side(style='thin'),
                                    top=Side(style='thin'),
                                    bottom=Side(style='thin'))

                for row_index, row in enumerate(worksheet.iter_rows(min_row=2, max_row=worksheet.max_row, min_col=1, max_col=worksheet.max_column), start=2):
                    fill = pink_fill if row_index % 2 == 0 else white_fill
                    for cell_index, cell in enumerate(row, start=1):

                        if cell.value == '-':
                            cell.alignment = center_alignment
                        else:
                            cell.alignment = left_alignment

                        cell.fill = fill
                        cell.border = thin_border
        output.seek(0)

        # Return the Excel file as a response
        headers = {
            'Content-Disposition': f'attachment; filename="AttendanceRecord.xlsx"'
        }
        return StreamingResponse(output, headers=headers, media_type='application/vnd.openxmlformats-officedocument.spreadsheetml.sheet')
    
    except HTTPException as http_exc:
        raise http_exc
    
    except Exception as e:
        raise HTTPException(status_code=400, detail="Error downloading attendance record")
    finally:
        session.close()