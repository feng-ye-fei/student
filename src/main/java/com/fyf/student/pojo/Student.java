package com.fyf.student.pojo;

import com.baomidou.mybatisplus.annotation.IdType;
import com.baomidou.mybatisplus.annotation.TableField;
import com.baomidou.mybatisplus.annotation.TableId;
import lombok.Data;

/**
 * @author fyf
 * @Description
 * @create 2026-06-09 17:53
 */

@Data//该注解的作用是自动生成get/set方法
public class Student {

    @TableId(type = IdType.AUTO)//作用：告诉 MyBatis-Plus 这是主键，并且是数据库自动增长
    private Integer id;
    private String name;
    private String sno;
    private String sex;
    private Integer age;

    // 强制绑定数据库的class字段，反引号规避SQL关键字冲突
    @TableField("`class`")
    private String clazz;
}
