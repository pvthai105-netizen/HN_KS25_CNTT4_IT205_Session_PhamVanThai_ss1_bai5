# kiến trúc và luồng thông tin
# 5 trường thông tin cần nhập vào là họ tên, mã bệnh nhân, nhiệt độ cơ thể, nhịp tim, cân nặng
# tên các biến sẽ là patient_name(str), patient_id(str), body_temperature(float), heart_rate(int), weight(float)
# chương trình sẽ cho người dùng nhập vào đầy đủ thông tin sau đó sẽ in ra phiếp khám bệnh, và cuối cùng là log hệ thống để dev check
# thiết kế câu nhập input: bạn hãy nhập và họ và tên(vd: Trần Văn A), ...
#code hoàn chỉnh
patient_name = input("Họ và tên(vd: Nguyễn Văn A):")
patient_id = input("Nhập mã bệnh nhân(vd: BN30699):")
body_temperature = float(input("Nhập vào nhiệt độ cơ thể bệnh nhân:"))
heart_rate = int(input("Nhập vào nhịp tim của bênh nhân:"))
weigh = float(input("Nhập vào cân nặng của bệnh nhân"))

print("----Phiếu Khám Bệnh----")
print(f"Bệnh nhân: {patient_name}")
print(f"Mã bệnh nhân: {patient_id}")
print(f"Thân nhiệt: {body_temperature} độ C")
print(f"Nhịp tim: {heart_rate} nhịp/phút")
print(f"Cân nặng: {weigh} Kg")

print("---Log type---")
print("Kiểu dữ liệu của tên bệnh nhân là: ", type(patient_name))
print("Kiểu dữ liệu của mã bệnh nhân là: ", type(patient_id))
print("Kiểu dữ liệu của thân nhiệt bệnh nhân là: ", type(body_temperature))
print("Kiểu dữ liệu của nhịp tim bệnh nhân là: ", type(heart_rate))
print("Kiểu dữ liệu của cân nặng bệnh nhân là: ", type(weigh))