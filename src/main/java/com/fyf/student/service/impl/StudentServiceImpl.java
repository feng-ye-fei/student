package com.fyf.student.service.impl;

import com.baomidou.mybatisplus.extension.service.impl.ServiceImpl;
import com.fyf.student.mapper.StudentMapper;
import com.fyf.student.pojo.Student;
import com.fyf.student.service.StudentService;
import org.springframework.stereotype.Service;

/**
 * @author fyf
 * @Description
 * @create 2026-06-09 18:02
 */

@Service//@Service = 告诉 Spring 这是业务类
public class StudentServiceImpl extends ServiceImpl<StudentMapper, Student> implements StudentService {

}
