from django.core.exceptions import ValidationError


MAX_UPLOAD_SIZE = 10 * 1024 * 1024


def validate_upload_size(upload):
    if upload.size > MAX_UPLOAD_SIZE:
        raise ValidationError('Files must be 10 MB or smaller.')


def validate_pdf_upload(upload):
    validate_upload_size(upload)
    initial_position = upload.tell()
    header = upload.read(5)
    upload.seek(initial_position)
    if header != b'%PDF-':
        raise ValidationError('Upload a valid PDF file.')
