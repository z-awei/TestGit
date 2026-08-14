# 验证 pre-commit.ci 自动修复：提PR时以下代码风格问题应被自动修复
# 问题1: 行尾多余空格 -> 由 trailing-whitespace 钩子自动移除   
# 问题2: 文件末尾无换行符 -> 由 end-of-file-fixer 钩子自动修复


def greet(name):   
    message ="Hello, "+ name
    print( message )
    return message   


if __name__ == "__main__":
    greet( "world" )