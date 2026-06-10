package com.fyf.student.mapper;

import com.baomidou.mybatisplus.core.mapper.BaseMapper;
import com.fyf.student.pojo.Student;
import org.apache.ibatis.annotations.Mapper;

/**
 * @author fyf
 * @Description
 * @create 2026-06-09 17:58
 */

@Mapper//告诉 Spring：这是操作数据库的接口，交给我管理。
public interface StudentMapper extends BaseMapper<Student> {
//BaseMapper<Student>是 MyBatis-Plus 提供的超级工具，继承后自动拥有：
//查询所有
//根据 ID 查询
//新增
//修改
//删除
}
