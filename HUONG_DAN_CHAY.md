# Lab19 — hoàn tất lượt chạy để nộp

Notebook đã điền các hàm, quyết định dữ liệu, tiêu chí trước train và Q1–Q10. Các câu trả lời tự lấy số liệu từ chính lượt chạy. Chưa có kết quả thực nghiệm được tạo trước.

## Cách chạy trên Kaggle

1. Import `lab_day19_student.ipynb` vào Kaggle Notebook.
2. Bật Internet và GPU; chạy trong `/kaggle/working`.
3. Chọn **Save Version → Save & Run All**. Kiểm tra `device = cuda | epochs = 15` và ô cuối tạo `submission.zip`.
4. Tải notebook **có output** và ZIP của cùng phiên bản; giải nén hai JSON vào `submission/` trong repo này. Nếu Download code thiếu output, dùng cách nbconvert trong `GUIDE_KAGGLE_WINDOWS.md`.

Các quyết định L03/L05/L07 và hàng chờ pool được thực hiện tự động. Ngưỡng cố định trước train: recall người tối B−A ≥ 0.02 và mAP50 A−B ≤ 0.01. Kết luận tự ghi theo số đo, kể cả B không đạt.

## Chạy local

Dùng Python có PyTorch CUDA. Không dùng môi trường chỉ có PyTorch CPU.

```powershell
python -m pip install "ultralytics==8.4.171" nbclient nbformat ipykernel
python run_lab.py
```

`run_lab.py` dùng đúng interpreter đang gọi để chạy notebook, giữ output thật cả khi gặp lỗi. Notebook đặt `workers=0` cho train để chạy trên Windows.

Kiểm tra riêng 10 hàm bằng dữ liệu thử (không thay thế train/đánh giá):

```powershell
python verify_lab.py
```

## Kiểm tra và push sau khi lượt chạy thành công

Phải có notebook có output cùng `submission/ket_qua.json` và `submission/manifest_D19-v2.json`. Không đưa ảnh, trọng số hay môi trường Python lên Git.

```powershell
git add -- lab_day19_student.ipynb submission/ket_qua.json submission/manifest_D19-v2.json
git diff --cached --stat
git commit -m "Complete Lab19 data-centric AI experiments and submission"
git push origin main
```

Nộp URL repo fork trên LMS theo hạn lớp. Phần bonus chưa bật.
