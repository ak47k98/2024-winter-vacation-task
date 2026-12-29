
from ultralytics import YOLO
import cv2
import os

def predict(chosen_model, img, classes=[], conf=0.0):
    if classes:
        results = chosen_model.predict(img, classes=classes, conf=conf)
    else:
        results = chosen_model.predict(img, conf=conf)

    return results


def predict_and_detect(chosen_model, img, classes=[], conf=0.0, rectangle_thickness=2, text_thickness=2):
    results = predict(chosen_model, img, classes, conf=conf)
    for result in results:
        for box in result.boxes:
            cv2.rectangle(img, (int(box.xyxy[0][0]), int(box.xyxy[0][1])),
                          (int(box.xyxy[0][2]), int(box.xyxy[0][3])), (255, 0, 0), rectangle_thickness)
            
            # 获取类别名称和置信度，并格式化显示文本
            class_name = result.names[int(box.cls[0])]
            confidence = box.conf[0]  # 获取置信度（通常为一个单元素数组）
            text = f"{class_name} {confidence:.2f}"

            cv2.putText(img, text,
                        (int(box.xyxy[0][0]), int(box.xyxy[0][1]) - 10),
                        cv2.FONT_HERSHEY_PLAIN, 1, (255, 0, 0), text_thickness)
    return img, results

model = YOLO("./runs/train/r_person_yolov5l4/weights/best.pt")


image_folder_path = './r_person/images/val'
image_extensions = ['.jpg', '.jpeg', '.png', '.gif', '.bmp']
image_files = [f for f in os.listdir(image_folder_path) if os.path.splitext(f)[1].lower() in image_extensions]

label_folder_path = './r_person/labels/val'



for img in image_files:
    # # read the image
    image_path = os.path.join(image_folder_path,img)
    print("当前读取的图片路径为：",image_path)
    if not os.path.exists(image_path):
        print(f"文件路径不存在：{image_path}")
    else:
        # 尝试读取图像
        image = cv2.imread(image_path)
        if image is None:
            print(f"无法读取图像文件：{image_path}，请检查文件格式或路径是否正确。")
        else:
            # 如果读取成功，显示图像
            cv2.imshow("Image", image)


            # 获取图像的高度（height）、宽度（width）和通道数（channels）
            image_height, image_width, channels = image.shape
            print(f"图像大小为{image_height}*{image_width}")
    result_img, _ = predict_and_detect(model, image, classes=[], conf=0.5)

    # 在图片中标注出正确的识别框
    label_file = os.path.splitext(img)[0]+'.txt'
    print("对应的Label文件是",label_file)
    label_path = os.path.join(label_folder_path,label_file)
    if not os.path.exists(label_path):
        print(f"文件路径不存在：{label_path}")
    else:
        # 尝试读取Label数据
        with open(label_path, 'r', encoding='utf-8') as file:
            lines = file.readlines()  # 一次性读取所有行，形成一个列表
            for line in lines:
                line = line.strip()  # 去除行末的换行符或空格
                print(line)
                liness =  line.split(' ')
                x=float(liness[1])
                y=float(liness[2])
                width=float(liness[3])
                height=float(liness[4])
                print("X=",liness[1],"Y=",liness[2],"width=",liness[3],"height=",liness[4])
                pt1 = (int((x-width/2)*image_width),int((y-height/2)*image_height))    #pt1为矩阵左上角坐标（x1,y1）
                pt2 = (int((x+width/2)*image_width),int((y+height/2)*image_height))    #pt2为矩阵右下角坐标（x2,y2）
                print(f"pt1{pt1}    pt2{pt2}")
                cv2.rectangle(result_img, pt1, pt2, (0, 255, 0), 2)
            
                # 获取类别名称和置信度，并格式化显示文本
                class_name = "R"
                # confidence = box.conf[0]  # 获取置信度（通常为一个单元素数组）
                # text = f"{class_name} {confidence:.2f}"

                cv2.putText(result_img, class_name,
                            (int((x-width/2)*image_width),int((y-height/2)*image_height-10)),
                            cv2.FONT_HERSHEY_PLAIN, 1, (0, 255, 0), 1)
    
    # img_name = os.path.splitext(img)
    result_path = os.path.join("./result",img)
    print("保存路径为：",result_path)
    
    cv2.imwrite(result_path, result_img)
    # cv2.waitKey(0)