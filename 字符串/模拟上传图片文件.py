filename = input('请输入上传文件：')
if filename != '':
    if filename.find('.') == -1 or filename.find('.') == len(filename) - 1:
        print('文件格式不正确！')
    else:
        if filename.endswith(('png', 'jpg', 'gif')):
            print('图片文件可以上传！')
        else:
            print('文件格式不正确，不能上传！')
